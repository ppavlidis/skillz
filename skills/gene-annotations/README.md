# gene-annotations

Bidirectional gene ↔ GO term annotation lookups with default child-propagation,
authoritative sources only (GOA via QuickGO, GO Consortium GAF files), and full
provenance per call.

See [`SKILL.md`](SKILL.md) for the full design contract.

## Quick start

```bash
# Genes annotated to apoptosis (GO:0006915), including descendants
python scripts/annotate.py genes_with_annotation GO:0006915

# Only directly annotated (no descendants)
python scripts/annotate.py genes_with_annotation GO:0006915 --direct

# GO annotations for TP53 (symbol resolved to UniProt automatically)
python scripts/annotate.py annotations_of_gene TP53

# Mouse: annotations of insulin
python scripts/annotate.py annotations_of_gene Ins1 --species mouse

# Use GAF (GO Consortium per-species file) instead of GOA's REST
python scripts/annotate.py genes_with_annotation GO:0006915 --source gaf
```

Each call prints the path of the produced TSV to stdout. Sidecar `.meta.json`
next to every TSV records source URL, propagation flag, evidence codes,
species, sha256s.

## Why Gemma isn't a default option

Gemma is authoritative for its own dataset curation, but it *republishes*
upstream GO annotations and is not the source of record. For gene-GO annotations
the sources are GOA (EBI) and the GO Consortium GAF files. This skill does not
expose Gemma as an option, to avoid silently picking the wrong authority.

## Dependencies

- Python 3.9+
- `requests`, `pandas`, `obonet` (`gaf` source)

## Tests

```bash
.venv/bin/pytest tests/             # cache-only, fast, no network
.venv/bin/pytest tests/ --network   # adds live-fetch smoke tests
```
