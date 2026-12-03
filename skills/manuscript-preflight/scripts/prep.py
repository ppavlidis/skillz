#!/usr/bin/env python3
"""Prepare a manuscript for preflight or critique: numbered text, input hashes, repo state, drafting leftovers, numbers and citations.
Standard library only; .pdf needs pdftotext (poppler) on PATH.  Inputs are read, never changed.  No network.
Usage: python3 -I prep.py --out DIR FILE [FILE ...] [--repo DIR ...]"""
import argparse, csv, hashlib, json, os, re, subprocess, sys, zipfile, xml.etree.ElementTree as ET
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
def paragraphs(xml):
    for p in ET.fromstring(xml).iter(W + "p"):
        out = []
        for e in p.iter():
            if e.tag == W + "t": out.append(e.text or "")
            elif e.tag == W + "tab": out.append("\t")
            elif e.tag in (W + "br", W + "cr"): out.append(" ")
        yield "".join(out)
def docx(path, notes):
    z = zipfile.ZipFile(path); names = z.namelist(); body = z.read("word/document.xml")
    lines = list(paragraphs(body))
    for part, label in (("word/footnotes.xml", "FOOTNOTE"), ("word/endnotes.xml", "ENDNOTE")):
        if part in names: lines += [f"[{label}] {t}" for t in paragraphs(z.read(part)) if t.strip()]
    if "word/comments.xml" in names:
        for c in ET.fromstring(z.read("word/comments.xml")).iter(W + "comment"):
            notes.append(("word comment", c.get(W + "author", ""), "".join(t.text or "" for t in c.iter(W + "t"))))
    root = ET.fromstring(body)
    n = sum(1 for _ in root.iter(W + "ins")) + sum(1 for _ in root.iter(W + "del"))
    if n: notes.append(("tracked changes", "", f"{n} insertions or deletions not accepted; the text here shows insertions and omits deletions"))
    return lines
def text_of(path, notes):
    ext = path.rsplit(".", 1)[-1].lower()
    if ext == "docx": return docx(path, notes)
    if ext == "pdf":
        r = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, errors="replace")
        if r.returncode: sys.exit(f"pdftotext failed on {path}: {r.stderr[:200]}")
        return r.stdout.split("\n")
    if ext in ("md", "txt", "tex", "rmd", "qmd", "rst"): return open(path, errors="replace").read().split("\n")
    sys.exit(f"unsupported file type: {path} (export to docx, pdf, tex or md)")
RESIDUE = [("marker", r"\b(TODO|FIXME|TBD|XXX+)\b|\?\?+"),
           ("citation placeholder", r"(?i)\[\s*(cite|citation|ref|refs)\b[^\]]*\]|\(\s*cite[^)]*\)|\[\?\]|\bUNVERIFIED\b"),
           ("bracketed note in capitals", r"[\[(][A-Z][A-Z ,'?.!-]{9,}[\])]"),
           ("hidden comment", r"<!--|%\s*(TODO|FIXME|NOTE)|\\todo\{"),
           ("number placeholder", r"(?<![A-Za-z])(N|n)\s*=\s*(XX|\?|__)")]
NUM = re.compile(r"(?<![A-Za-z0-9_.@/-])[-+−]?\d{1,3}(?:,\d{3})+(?:\.\d+)?%?|(?<![A-Za-z0-9_.@/,-])[-+−]?\d+(?:\.\d+)?(?:\s?[×x]\s?10\^?[-−]?\d+|e-?\d+)?%?(?![A-Za-z0-9_])")
CITE = [("citekey", r"(?<![A-Za-z0-9.])@([A-Za-z][A-Za-z0-9_:-]{3,})"), ("latex", r"\\[a-zA-Z]*cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}"),
        ("doi", r"\b(10\.\d{4,9}/[^\s\"<>\]\[;,]+)"), ("pmid", r"PMID:?\s*(\d{4,9})")]
def git(repo, *a):
    r = subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None
def main():
    ap = argparse.ArgumentParser(description=__doc__); ap.add_argument("--out", required=True); ap.add_argument("files", nargs="+"); ap.add_argument("--repo", action="append", default=[])
    a = ap.parse_args(); os.makedirs(f"{a.out}/text", exist_ok=True)
    man = {"files": [], "repos": []}; residue, numbers, cites = [], [], []; used = set()
    for f in a.files:
        notes = []; lines = text_of(f, notes); base = os.path.basename(f); name = base + ".txt"; k = 2
        while name in used: name = f"{base}.{k}.txt"; k += 1
        used.add(name)
        open(f"{a.out}/text/{name}", "w").write("".join(f"{i}\t{l}\n" for i, l in enumerate(lines, 1)))
        man["files"].append({"path": os.path.abspath(f), "sha256": hashlib.sha256(open(f, "rb").read()).hexdigest(), "text": f"text/{name}", "lines": len(lines)})
        residue += [(name, "", kind, f"{who}: {t}" if who else t) for kind, who, t in notes]
        for i, l in enumerate(lines, 1):
            for kind, rx in RESIDUE:
                for m in re.finditer(rx, l): residue.append((name, i, kind, l[max(0, m.start() - 60):m.end() + 60]))
            for m in NUM.finditer(re.sub(CITE[2][1], lambda d: " " * len(d.group(0)), l)): numbers.append((name, i, m.group(0), l[max(0, m.start() - 70):m.end() + 50]))
            for kind, rx in CITE:
                for m in re.finditer(rx, l):
                    for key in (m.group(1).split(",") if kind == "latex" else [m.group(1)]): cites.append((name, i, kind, key.strip().rstrip(".)")))
    for r in a.repo:
        st = git(r, "status", "--porcelain")
        man["repos"].append({"path": os.path.abspath(r), "commit": git(r, "rev-parse", "HEAD"), "branch": git(r, "rev-parse", "--abbrev-ref", "HEAD"),
                             "uncommitted_files": None if st is None else len([x for x in st.split("\n") if x])})
    json.dump(man, open(f"{a.out}/manifest.json", "w"), indent=1)
    for fn, head, rows in (("residue.tsv", ["file", "line", "kind", "context"], residue), ("numbers.tsv", ["file", "line", "number", "context"], numbers),
                           ("citations.tsv", ["file", "line", "kind", "key"], cites)):
        with open(f"{a.out}/{fn}", "w", newline="") as o:
            w = csv.writer(o, delimiter="\t", lineterminator="\n"); w.writerow(head)
            w.writerows([[re.sub(r"[\t\r\n]+", " ", str(v)) for v in row] for row in rows])
    print(f"files {len(man['files'])}  drafting leftovers {len(residue)}  numbers {len(numbers)}  citation mentions {len(cites)} ({len({c[3] for c in cites})} distinct)")
if __name__ == "__main__": main()
