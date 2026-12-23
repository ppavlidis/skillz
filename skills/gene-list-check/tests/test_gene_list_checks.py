import json
import sys
from pathlib import Path

import pytest

pd = pytest.importorskip("pandas")
pytest.importorskip("statsmodels")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import gene_list_checks as glc  # noqa: E402


def _setup(tmp_path):
    syms = [f"G{i}" for i in range(40)]
    pd.DataFrame({"gene_symbol": syms, "v": [i / 40 for i in range(40)]}).to_csv(tmp_path / "p.tsv", sep="\t", index=False)
    pd.DataFrame({"symbol": syms, "s": [int(i < 10) for i in range(40)]}).to_csv(tmp_path / "a.tsv", sep="\t", index=False)
    (tmp_path / "hits.txt").write_text("G0\nG1\nG2\nG30\n")
    cfg = {"priors": [{"name": "p", "path": "p.tsv", "symbol": "gene_symbol", "value": "v"}],
           "fraction_priors": [{"name": "absent", "path": "none.tsv", "symbol": "symbol", "value": "v"}],
           "axis": {"path": "a.tsv", "symbol": "symbol", "sets": ["s"]}}
    (tmp_path / "c.json").write_text(json.dumps(cfg))
    return ["--hits", str(tmp_path / "hits.txt"), "--config", str(tmp_path / "c.json"), "--out", str(tmp_path)]


def test_missing_table_is_skipped_and_set_columns(tmp_path, monkeypatch):
    monkeypatch.delenv("GENE_LIST_DATA", raising=False)
    glc.main(_setup(tmp_path))
    out = tmp_path / "list_gene_list_checks.tsv"
    assert "absent missing" in out.read_text()
    df = pd.read_csv(out, sep="\t", comment="#").set_index("check")
    row = df.loc["axis set s"]
    assert (row.overlap, row.set_size) == (3, 10)
    assert pd.isna(row.hits_median)
    assert df.loc["absent", "extra"].startswith("skipped:")


def test_no_usable_table_fails(tmp_path):
    args = _setup(tmp_path)
    with pytest.raises(SystemExit):
        glc.main(args + ["--data-root", str(tmp_path / "nowhere")])
