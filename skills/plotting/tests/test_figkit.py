import json, os, sys
import matplotlib
matplotlib.use("Agg")
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
import pavlab_figkit as fk

def build(tmp):
    data = tmp / "d.tsv"; data.write_text("x\n1\n")
    fig = fk.figure(70); gs = fig.add_gridspec(1, 2, wspace=0.6, left=0.16, right=0.97, top=0.85, bottom=0.2)
    a = fig.add_subplot(gs[0]); y = np.arange(5)
    a.barh(y, [-5, -4, -3, -2, -1], color=[fk.ACCENT, fk.lighten(fk.ACCENT, 0.6)] * 2 + [fk.ACCENT]); a.set_yticks(y, [f"set {i}" for i in y])
    a.grid(axis="y", visible=False); a.grid(axis="x", visible=True); a.set_title("Difference by dataset"); a.set_xlabel("Difference (cases minus controls)")
    b = fig.add_subplot(gs[1]); b.plot([1, 10, 100], [1, 100, 10000], "-o", color=fk.ACCENT, label="observed"); b.set_xscale("log"); b.set_yscale("log"); b.legend()
    b.set_title("Counts"); fk.letter(a, "a"); fk.letter(b, "b")
    return fk.save(fig, "t", __file__, inputs=[data], out_dir=tmp / "out", root=tmp)

def test_save(tmp_path):
    meta = json.loads(build(tmp_path).read_text())
    assert meta["inputs"].keys() == {"d.tsv"}
    svg = (tmp_path / "out" / "t.svg").read_text()
    assert "DejaVu" not in svg and ">observed<" in svg
    first = svg; build(tmp_path)
    assert (tmp_path / "out" / "t.svg").read_text() == first
