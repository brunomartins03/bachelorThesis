"""Render the mapping-review charts at slide size, as PDF, for the defense slides.

Reuses the chart functions of `codes/mapping_analysis` (same data, same palette, same ordering as
the thesis figures) but sets each figure to the exact size it takes on its slide, so the
slides include them unscaled and the 9 pt text stays 9 pt. The thesis figures are not touched.

Run from codes/mapping_analysis, so its environment and config are used:

    cd codes/mapping_analysis
    uv run python ../../slides/scripts/render_mapping_figures.py ../../slides/figures [preview_dir]

The optional second argument writes PNG previews there.
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import MaxNLocator

from mapping_analysis import figures as F
from mapping_analysis.data import load

FONT = 9  # pt at the final size

# Shorter column labels for the two-sided map, so its rotated labels take less height.
SHORT = {
    "Reinforcement learning": "RL",
    "Retrieval-augmented": "RAG",
    "Fixed pipeline with feedback": "Fixed pipeline",
    "Training-data synthesis": "Data synthesis",
    "Pre-LLM neural": "Pre-LLM",
    "Semantic (automatic)": "Sem. (auto)",
    "Semantic (human)": "Sem. (human)",
    "Compiler / type-checker errors": "Compiler errors",
    "Hybrid (2 or more strategies)": "Hybrid (2+)",
    "Back-translation consistency": "Back-translation",
    "Semantic equivalence check": "Sem. equivalence",
    "Textbook / undergraduate": "Textbook / undergrad.",
    "Graduate / research": "Graduate / research",
    "Semantic\n(automatic)": "Sem.\n(auto)",
    "Semantic\n(human)": "Sem.\n(human)",
}


def shorten(fig, axes: str = "xy", rotate: bool = False) -> None:
    """Swap long category labels for the short ones in SHORT."""
    ax = fig.axes[0]
    if "y" in axes:
        ys = [t.get_text() for t in ax.get_yticklabels()]
        ax.set_yticks(ax.get_yticks(), [SHORT.get(t, t) for t in ys])
    if "x" in axes:
        xs = [t.get_text() for t in ax.get_xticklabels()]
        kw = {"rotation": 35, "ha": "right"} if rotate else {}
        ax.set_xticks(ax.get_xticks(), [SHORT.get(t, t) for t in xs], **kw)


def short_sized(make, width: float, height: float, axes: str = "y", rotate: bool = False,
                tight: bool = False, bubbles=None):
    """Like sized(), with the long category labels shortened first."""

    def build(d):
        F.WIDTH = width
        size = F._bubble_size
        if bubbles:
            F._bubble_size = bubbles
        fig = make(d)
        F._bubble_size = size
        shorten(fig, axes, rotate)
        ax = fig.axes[0]
        for t in ax.texts:  # counts inside bubbles and cells
            t.set_fontsize(FONT - 2)
        ax.tick_params(axis="x", labelsize=FONT - 1)
        fig.set_size_inches(width, height)
        if not tight:
            fig.set_layout_engine("constrained")
        return fig, tight

    return build


def prisma(d):
    from mapping_analysis.prisma import prisma_flow
    return prisma_flow(d), True  # crop the empty margins


def sized(make, width: float, height: float):
    """A chart laid out by constrained layout at exactly width x height inches."""

    def build(d):
        F.WIDTH = width
        fig = make(d)
        fig.set_size_inches(width, height)
        fig.set_layout_engine("constrained")
        return fig, False

    return build


def years(d):
    F.WIDTH = 3.2
    fig = F.bar_years(d)
    fig.set_size_inches(3.2, 1.5)
    fig.set_layout_engine("constrained")
    ax = fig.axes[0]
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax.tick_params(axis="x", labelsize=FONT - 1.5)
    handles, labels = ax.get_legend_handles_labels()  # legend at the right: the slide is wide
    ax.legend(handles, labels, loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=FONT - 1,
              handlelength=1.0)
    return fig, False


def two_sided(d):
    F.WIDTH = 5.7
    fig = F.FIGURES["mapping_bubble_two_sided"](d)
    fig.set_size_inches(5.7, 1.95)
    ax = fig.axes[0]
    for t in ax.texts[:-2]:  # cell counts (the last two texts are the facet titles)
        t.set_fontsize(FONT - 2)
    labels = [t.get_text() for t in ax.get_xticklabels()]
    ax.set_xticks(ax.get_xticks(), [SHORT.get(s, s) for s in labels], rotation=35, ha="right",
                  fontsize=FONT - 1)
    # outline the two gaps of the map: the Document row and the Agentic column
    rows = [t.get_text() for t in ax.get_yticklabels()]
    xs = ax.get_xticks()
    gap = {"fill": False, "edgecolor": "#d62728", "linewidth": 1.5, "linestyle": "--",
           "zorder": 5, "clip_on": False}
    y = rows.index("Document")
    ax.add_patch(Rectangle((-0.55, y - 0.42), xs[-1] + 1.1, 0.84, **gap))
    x = xs[labels.index("Agentic")]
    ax.add_patch(Rectangle((x - 0.42, -0.47), 0.84, len(rows) - 0.06, **gap))
    return fig, True  # facet titles are free texts: keep the tight bounding box


def main(out_dir: Path, preview_dir: Path | None = None) -> None:
    data = load(Path(F.__file__).resolve().parents[2] / "config.toml")
    F._style()
    plt.rcParams.update({"font.size": FONT, "axes.titlesize": FONT + 1,
                         "savefig.bbox": "standard"})  # exact sizes, unless tight below
    # smaller bubbles: the slide grid is much tighter than the thesis page
    F._bubble_size = lambda n, nmax: 0 if n == 0 else 30 + 160 * n / max(nmax, 1)

    charts = {
        "slides_ai_strategy": short_sized(F.FIGURES["mapping_ai_strategy"], 2.9, 2.1),
        "slides_granularity": sized(F.FIGURES["mapping_granularity"], 2.85, 1.75),
        "slides_evaluation_types": sized(F.FIGURES["mapping_evaluation_types"], 2.85, 1.3),
        "slides_years": years,
        "slides_bubble_two_sided": two_sided,
        "slides_feedback_signals": short_sized(F.FIGURES["mapping_feedback_signals"], 2.75, 2.0),
        "slides_input_domain": short_sized(F.FIGURES["mapping_input_domain"], 2.75, 1.5),
        "slides_formal_system": short_sized(F.FIGURES["mapping_formal_system"], 2.75, 1.95),
        "slides_bubble_granularity_strategy": short_sized(
            F.FIGURES["mapping_bubble_granularity_strategy"], 5.6, 2.3, "x", rotate=True,
            bubbles=lambda n, nmax: 0 if n == 0 else 70 + 230 * n / max(nmax, 1)),
        "slides_heatmap_strategy_evaluation": short_sized(
            F.FIGURES["mapping_heatmap_strategy_evaluation"], 3.7, 2.75, "xy"),
        "slides_prisma_flow": prisma,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, make in charts.items():
        fig, tight = make(data)
        bbox = {"bbox_inches": "tight"} if tight else {}
        fig.savefig(out_dir / f"{name}.pdf", **bbox)
        if preview_dir:
            preview_dir.mkdir(parents=True, exist_ok=True)
            fig.savefig(preview_dir / f"{name}.png", dpi=110, **bbox)
        plt.close(fig)
        print("wrote", out_dir / f"{name}.pdf")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(),
         Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else None)
