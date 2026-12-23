---
name: gene-list-check
description: Report where a human gene list sits on differential-expression (DE) priors, and its overlap with configured gene sets and gene scores (for example confounder signatures). Use whenever a differential-expression hit list, gene set or candidate-gene list comes up, or the user asks for "DE prior" or "check this gene list".
---

# gene-list-check

If `local.md` exists in this skill's folder, read it first: it says which table config to use and adds the owner's rules.

Run the script, do not copy or rewrite it:

```bash
python3 <this skill's folder>/scripts/gene_list_checks.py --hits hits.txt [--universe tested.txt] --label NAME --out DIR --config tables.json
```

`hits.txt` / `tested.txt`: one HGNC symbol per line, or a TSV with symbols in the first column. Give `--universe` whenever the tested genes are known: without it the comparison is against every gene in each table, which inflates the result. Put DIR in the analysis folder, or a scratch folder for a one-off.

## Reference tables

**No tables are distributed with this skill.** Supply your own; without them it cannot run. Name them in a JSON config, passed as `--config` or `$GENE_LIST_CHECKS_CONFIG`. Every section is optional.

```json
{
  "root": "~/path/to/tables",
  "priors": [{"name": "global", "path": "de_prior.tsv", "symbol": "gene_symbol", "value": "de_prior_norm"}],
  "fraction_priors": [{"name": "my prior", "path": "frac.tsv", "symbol": "symbol", "value": "frac_de", "threshold": 0.2}],
  "axis": {"path": "genes.tsv.gz", "symbol": "symbol",
           "sets": ["setA_0_1_column"], "sizes": ["score_column"],
           "expression": "tpm_column", "de_prior": "de_prior_column", "length": "length_column"}
}
```

Tables are tab-separated, optionally gzipped, with `#` comment lines allowed. `--data-root` or `$GENE_LIST_DATA` overrides `root`.

- `priors`: one row per gene with a score of how often it is differentially expressed across unrelated studies (see Crow et al. 2019, *PNAS*, doi:10.1073/pnas.1802973116).
- `fraction_priors`: the same idea as a fraction of contrasts, with a threshold.
- `axis`: one row per gene in the background. `sets` are 0/1 membership columns, `sizes` are continuous scores. The three covariate columns are needed for the adjusted odds ratio.

### Getting a DE prior

**Start with the published one.** Crow et al. 2019 (*PNAS*, doi:10.1073/pnas.1802973116) ranks human genes by how often they are differentially expressed. Download `DE_Prior.txt` from <https://github.com/maggiecrow/DEprior> and point a config at it:

```json
{"root": "~/de-prior",
 "priors": [{"name": "Crow 2019", "path": "DE_Prior.txt", "symbol": "Gene_Name", "value": "DE_Prior_Rank"}]}
```

**Or build your own** for a tissue or assay: collect differential-expression hit lists from many unrelated studies, count for each gene the number of lists it appears in, and rank the genes (0 to 1). Include the genes that never appear, and leave out studies of the question you are testing.

**Gene sets and scores** (the `axis` section) are your own: any table with one row per gene, for example genes associated with a confounder you care about.

## Reporting
- DE prior: median of hits against the rest, and share in the top decile, for each prior.
- Sets: `overlap` and `set_size` columns, odds ratio, and the odds ratio adjusted for expression, DE prior and gene length.
- State how many symbols matched.
- Overlap is a property of the list. It does not show that the samples differ in whatever the set was derived from (for example pH or agonal state); that needs donor measurements.
- The Fisher and Mann-Whitney P values treat genes as independent and are too small for co-regulated genes. Lead with counts and odds ratios.
- Report any `skipped:` row: that check did not run.
