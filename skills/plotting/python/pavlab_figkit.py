"""Manuscript figures: each figure is ONE matplotlib figure at final print size, every panel an axes in a GridSpec, so
text size, line weight and panel letters are identical across panels and figures.  No source lines on the page: the
legend in the text says what each panel shows, and provenance goes to a *_meta.json sidecar written by save().

Generalized from the figkit.py of the Pavlidis lab's 2026 schizophrenia post-mortem papers.  Self-contained (copy it
into a paper's repository so the figures build without the skill installed).

    import pavlab_figkit as fk
    fig = fk.figure(150)                      # height in mm; width 180 mm (double column)
    gs = fig.add_gridspec(2, 2)
    ax = fig.add_subplot(gs[0, 0]); ...
    fk.letter(ax, "a")
    fk.save(fig, "fig_ph", __file__, inputs=[...], out_dir="figures/results", root=".")
"""
from __future__ import annotations
import hashlib, json, os
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, LogFormatter, NullFormatter

MM = 1 / 25.4
WIDTH_MM = 180
ACCENT, ACCENT_2, ACCENT_3, ACCENT_4 = "#2563eb", "#10b981", "#f59e0b", "#ef4444"
NEUTRAL, GRID, TEXT, SUBTLE = "#9ca3af", "#e5e7eb", "#1f2937", "#6b7280"
UP, DOWN = ACCENT, ACCENT_4
SMALL = 6.5   # in-panel annotations, category tick labels
TINY = 5.2    # dense gene labels only

RC = {
    "font.family": ["Helvetica", "Arial", "sans-serif"], "font.sans-serif": ["Helvetica", "Arial"],
    "mathtext.fontset": "custom", "mathtext.rm": "Helvetica", "mathtext.it": "Helvetica:italic", "mathtext.bf": "Helvetica:bold",
    "svg.fonttype": "none", "svg.hashsalt": "figkit",   # fixed ids: an unchanged figure rebuilds to the same SVG
    "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8, "axes.titleweight": "normal", "axes.titlelocation": "left",
    "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7, "legend.frameon": False,
    "axes.edgecolor": TEXT, "axes.labelcolor": TEXT, "axes.linewidth": 0.6, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "axes.grid.axis": "y", "axes.axisbelow": True, "grid.color": GRID, "grid.linewidth": 0.4,
    "xtick.color": SUBTLE, "ytick.color": SUBTLE, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5, "lines.linewidth": 1.0, "lines.markersize": 3.5,
    "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
}

def lighten(hex_color: str, frac: float = 0.55) -> str:
    """Blend a hex colour with white (frac = white fraction); e.g. the non-significant bars beside the significant."""
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#" + "".join(f"{int(v + (255 - v) * frac):02x}" for v in (r, g, b))

def apply_style() -> None:
    plt.rcParams.update(RC)

def figure(height_mm: float, width_mm: float = WIDTH_MM):
    apply_style()
    return plt.figure(figsize=(width_mm * MM, height_mm * MM))

def letter(ax, s: str, dx: float = -0.02, dy: float = 0.0, size: float = 10) -> None:
    """Bold panel letter (given case: a/b/c or A/B/C, as the journal wants) at the top-left of the axes' box,
    including its tick labels.  Call after the panel is drawn."""
    fig = ax.figure
    fig.canvas.draw()
    bb = ax.get_tightbbox(fig.canvas.get_renderer()).transformed(fig.transFigure.inverted())
    fig.text(max(bb.x0 + dx, 0.004), bb.y1 + dy, s, fontsize=size, fontweight="bold", color="black", ha="left", va="bottom")

def _plain_log_label(v, _pos=None) -> str:
    if v <= 0:
        return ""
    if v < 1e4:
        return f"{v:,.10g}"
    e = np.log10(v)
    return f"$10^{{{int(round(e))}}}$" if abs(e - round(e)) < 1e-9 else ""

def plain_log_ticks(fig) -> None:
    """Plain numbers (0.1, 1, 10, 1,000) on log axes that still use the default 10^n labels."""
    for ax in fig.axes:
        for axis, scale in ((ax.xaxis, ax.get_xscale()), (ax.yaxis, ax.get_yscale())):
            if scale == "log" and isinstance(axis.get_major_formatter(), LogFormatter):
                axis.set_major_formatter(FuncFormatter(_plain_log_label))
                axis.set_minor_formatter(NullFormatter())

def save(fig, name: str, script, inputs=(), notes: str = "", out_dir="figures/results", root=".", dpi: int = 300) -> Path:
    """Write <name>.svg, <name>.png and <name>_meta.json (hashes of outputs and input tables).  Paths in the sidecar
    are relative to root when inside it.  Returns the sidecar path."""
    out, root = Path(out_dir), Path(root).resolve()
    out.mkdir(parents=True, exist_ok=True)
    def rel(p):
        p = Path(p).resolve()
        return p.relative_to(root).as_posix() if root in p.parents else str(p).replace(str(Path.home()), "~", 1)
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    plain_log_ticks(fig)
    svg, png = out / f"{name}.svg", out / f"{name}.png"
    fig.savefig(svg, metadata={"Date": None})
    fig.savefig(png, dpi=dpi)
    plt.close(fig)
    meta = {"artifact": [svg.name, png.name], "sha256": {svg.name: sha(svg), png.name: sha(png)}, "script": rel(script),
            "inputs": {rel(p): sha(p) for p in inputs}, "built": datetime.now(timezone.utc).isoformat(timespec="seconds"), "notes": notes}
    side = out / f"{name}_meta.json"
    side.write_text(json.dumps(meta, indent=2) + "\n")
    return side
