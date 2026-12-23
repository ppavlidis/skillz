#!/usr/bin/env python3
"""Checks for a human gene list: differential-expression (DE) priors, and overlap with gene sets and continuous gene scores.

Usage:
  gene_list_checks.py --hits hits.txt [--universe tested.txt] [--label NAME] [--out DIR] --config tables.json [--data-root DIR]

The reference tables are not distributed with the skill. A JSON config names them (format in SKILL.md). The config may also be
given as $GENE_LIST_CHECKS_CONFIG. Relative table paths are resolved against --data-root, else $GENE_LIST_DATA, else the
config's "root", else the config's folder.

hits.txt / tested.txt: one HGNC symbol per line (or a TSV; first column is used). Without --universe, the universe is every gene
in the table being tested. Writes DIR/<label>_gene_list_checks.tsv with a provenance header."""
import argparse, gzip, hashlib, io, json, os, sys
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy.stats import fisher_exact, mannwhitneyu

COLUMNS = ["check", "n_hits", "n_rest", "hits_median", "rest_median", "overlap", "set_size", "stat", "P", "extra"]
COUNTS = ["n_hits", "n_rest", "overlap", "set_size"]


def sha(path):
    try:
        with open(path, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()[:12]
    except OSError:
        return "missing"


def tsv(path):
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, "rt") as f:
        return pd.read_csv(io.StringIO("".join(l for l in f if not l.startswith("#"))), sep="\t", low_memory=False)


def genes(path):
    with open(path) as f:
        return [l.split("\t")[0].strip() for l in f if l.strip() and not l.startswith("#")]


def indexed(table, path):
    return tsv(path).drop_duplicates(table["symbol"]).set_index(table["symbol"])


def mwu(a, b):
    return mannwhitneyu(a, b).pvalue if len(a) and len(b) else np.nan


def split(table, path, hits, universe):
    v = pd.to_numeric(indexed(table, path)[table["value"]], errors="coerce").dropna()
    u = v[v.index.isin(universe)] if universe else v
    return u, u[u.index.isin(hits)], u[~u.index.isin(hits)]


def medians(check, h, r, **extra):
    return dict(check=check, n_hits=len(h), n_rest=len(r), hits_median=round(h.median(), 3),
                rest_median=round(r.median(), 3), stat="Mann-Whitney", P=mwu(h, r), **extra)


def prior_rows(table, path, hits, universe):
    u, h, r = split(table, path, hits, universe)
    top = u >= u.quantile(.9)
    return [medians(f"DE prior ({table['name']})", h, r,
                    extra=f"top-decile share {top[h.index].mean():.3f} vs {top[r.index].mean():.3f}; matched {len(h)}/{len(hits)} symbols")]


def fraction_rows(table, path, hits, universe):
    _, h, r = split(table, path, hits, universe)
    t = table.get("threshold", 0.2)
    return [medians(f"DE fraction ({table['name']})", h, r,
                    extra=f"share {table['value']}>={t}: {(h >= t).mean():.3f} vs {(r >= t).mean():.3f}")]


def axis_rows(table, path, hits, universe):
    ax = indexed(table, path)
    u = ax[ax.index.isin(universe)] if universe else ax
    hit = u.index.isin(hits).astype(int)
    X = None
    if all(table.get(k) for k in ("expression", "de_prior", "length")):
        de, length = u[table["de_prior"]], u[table["length"]]
        cov = pd.DataFrame({"expr": np.log2(u[table["expression"]].fillna(0) + 1), "de": de.fillna(de.median()),
                            "llen": np.log10(length.fillna(length.median()))})
        X = sm.add_constant((cov - cov.mean()) / cov.std())
    rows = []
    for s in table.get("sets", []):
        y = u[s].values
        t = [[((hit == 1) & (y == 1)).sum(), ((hit == 1) & (y == 0)).sum()],
             [((hit == 0) & (y == 1)).sum(), ((hit == 0) & (y == 0)).sum()]]
        odds, p = fisher_exact(t)
        adj = "no covariates, unadjusted only"
        if X is not None:
            try:
                m = sm.Logit(hit, X.assign(axis=y)).fit(disp=0)
                adj = f"adjusted OR {np.exp(m.params['axis']):.2f}, P {m.pvalues['axis']:.3g}"
            except Exception:
                adj = "adjusted fit failed"
        rows.append(dict(check=f"axis set {s}", n_hits=int(hit.sum()), n_rest=int((hit == 0).sum()), overlap=int(t[0][0]),
                         set_size=int(y.sum()), stat="Fisher (OR in extra)", P=p,
                         extra=f"overlap {t[0][0]}, OR {odds:.2f}; {adj}"))
    for c in table.get("sizes", []):
        v = u[c]
        ok = v.notna().values
        rows.append(medians(f"axis size {c}", v[ok & (hit == 1)], v[ok & (hit == 0)], extra=""))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description="DE-prior and gene-set checks for a gene list.")
    ap.add_argument("--hits", required=True)
    ap.add_argument("--universe")
    ap.add_argument("--label", default="list")
    ap.add_argument("--out", default=".")
    ap.add_argument("--config", default=os.environ.get("GENE_LIST_CHECKS_CONFIG"))
    ap.add_argument("--data-root", default=os.environ.get("GENE_LIST_DATA"))
    a = ap.parse_args(argv)
    if not a.config:
        ap.error("no table config: pass --config or set GENE_LIST_CHECKS_CONFIG (format in SKILL.md)")
    with open(a.config) as f:
        cfg = json.load(f)
    root = os.path.expanduser(a.data_root or cfg.get("root") or os.path.dirname(os.path.abspath(a.config)))

    hits = set(genes(a.hits))
    universe = set(genes(a.universe)) if a.universe else None
    sections = [(prior_rows, t) for t in cfg.get("priors", [])]
    sections += [(fraction_rows, t) for t in cfg.get("fraction_priors", [])]
    sections += [(axis_rows, cfg["axis"])] if cfg.get("axis") else []

    rows, stamps, ran = [], [], 0
    for fn, table in sections:
        name = table.get("name", "axis")
        path = os.path.join(root, os.path.expanduser(table["path"]))
        stamps.append(f"{name} {sha(path)}")
        try:
            rows += fn(table, path, hits, universe)
            ran += 1
        except (OSError, KeyError, ValueError) as e:
            print(f"WARNING: skipped {name}: {e}", file=sys.stderr)
            rows.append(dict(check=name, extra=f"skipped: {e}"))
    if not ran:
        sys.exit("no table could be used; check the config and data root")

    out = pd.DataFrame(rows, columns=COLUMNS)
    out[COUNTS] = out[COUNTS].astype("Int64")
    os.makedirs(a.out, exist_ok=True)
    fn = f"{a.out}/{a.label}_gene_list_checks.tsv"
    with open(fn, "w") as f:
        f.write(f"# script: gene_list_checks.py; label {a.label}; hits {a.hits} sha256 {sha(a.hits)}"
                + (f"; universe {a.universe} sha256 {sha(a.universe)}" if a.universe else "") + "\n")
        f.write("# tables (sha256): " + "; ".join(stamps) + "\n")
        out.to_csv(f, sep="\t", index=False)
    pd.set_option("display.width", 250, "display.max_colwidth", 80)
    print(out.round(4).to_string(index=False, na_rep=""))
    print("->", fn)


if __name__ == "__main__":
    main()
