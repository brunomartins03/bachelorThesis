"""Charts of the mapping study, after the visualisations of Petersen et al. (2015, Sec. 4.4.5
and 5.1.4): bar plots per facet, bubble plots of two facets (one- and two-sided) and a
heatmap. Every chart is drawn from `MappingData`, so rerunning the build after adding a
row to studies.csv updates all of them.

To add a chart, write a function that takes (data) and returns a Figure, and register it in
FIGURES with the file name it is saved under.
"""

from __future__ import annotations

import textwrap
from collections.abc import Callable
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
from matplotlib.figure import Figure  # noqa: E402

from .codebook import FACETS  # noqa: E402
from .data import MappingData  # noqa: E402

# Validated reference palette (dataviz skill, references/palette.md), light mode.
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600"]  # categorical slots 1-4, fixed order
TEXT = "#191919"
TEXT_2 = "#666666"
GRID = "#e6e6e6"
SEQ = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]

WIDTH = 6.0  # inches, about the text width of the thesis


def _wrap(label: str, width: int = 12) -> str:
    return textwrap.fill(label, width=width, break_long_words=False)


def _style() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.edgecolor": TEXT_2,
        "axes.labelcolor": TEXT,
        "axes.titlesize": 10,
        "axes.titleweight": "bold",
        "axes.titlecolor": TEXT,
        "xtick.color": TEXT_2,
        "ytick.color": TEXT,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "legend.frameon": False,
        "ps.fonttype": 42,  # embed TrueType so the EPS text stays text
        "pdf.fonttype": 42,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.05,
    })




# -- bar charts ---------------------------------------------------------------------------


def bar_facet(data: MappingData, facet: str, keep_zeros: bool = True,
              extra: dict[str, list[int]] | None = None) -> Figure:
    """Horizontal bars, one per codebook value, in codebook order. Zero counts stay visible:
    an empty category (e.g. Document granularity) is a finding of a mapping study.
    `extra` bars (derived values such as Hybrid) are drawn last, lighter and set apart by a
    rule, so they do not read as one more coded category."""
    counts = data.counts(facet, keep_zeros=keep_zeros)
    if not keep_zeros:
        counts = {k: v for k, v in counts.items() if v}
    n_coded = len(counts)
    if extra:
        counts.update(extra)
    labels = [FACETS[facet].label(k) for k in counts]
    values = [len(v) for v in counts.values()]
    n = len(data.included)

    fig, ax = plt.subplots(figsize=(WIDTH, 0.32 * len(labels) + 0.5))
    y = range(len(labels))
    colors = [SERIES[0] if i < n_coded else SEQ[2] for i in y]
    ax.barh(y, values, height=0.62, color=colors)
    if n_coded < len(labels):
        ax.axhline(n_coded - 0.5, color=TEXT_2, linewidth=0.6, linestyle=(0, (2, 2)))
    ax.set_yticks(list(y), labels)
    ax.invert_yaxis()
    top = max(values + [1])
    for yi, v in zip(y, values, strict=True):
        pct = f" ({100 * v / n:.0f}%)" if n else ""
        ax.text(v + top * 0.01, yi, f"{v}{pct}", va="center", ha="left",
                color=TEXT if v else TEXT_2, fontsize=8.5)
    ax.set_xlim(0, top * 1.18)
    ax.xaxis.set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    return fig


def bar_years(data: MappingData) -> Figure:
    """Studies per year of first version, stacked by venue type."""
    years = data.years()
    vt = data.counts("venue_type", keep_zeros=False)
    kinds = list(vt)
    fig, ax = plt.subplots(figsize=(WIDTH, 2.6))
    xs = list(years)
    bottom = [0] * len(xs)
    for i, kind in enumerate(kinds):
        vals = [sum(1 for sid in years[y] if sid in vt[kind]) for y in xs]
        ax.bar(xs, vals, bottom=bottom, width=0.6, color=SERIES[i % len(SERIES)],
               edgecolor="white", linewidth=1.5, label=FACETS["venue_type"].label(kind))
        bottom = [b + v for b, v in zip(bottom, vals, strict=True)]
    for x, total in zip(xs, bottom, strict=True):
        ax.text(x, total + 0.15, str(total), ha="center", va="bottom", color=TEXT)
    ax.set_xticks(xs, [str(x) for x in xs])
    ax.set_ylabel("Studies")
    ax.set_ylim(0, max(bottom + [1]) * 1.2)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", length=0)
    if len(kinds) > 1:
        ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncols=len(kinds))
    return fig


def bar_datasets(data: MappingData) -> Figure:
    """Datasets/benchmarks used by at least `dataset_min_studies` included studies, split
    into the study that introduced it and the studies that reuse it."""
    k = data.config["analysis"].get("dataset_min_studies", 2)
    usage = {n: u for n, u in data.dataset_usage().items() if len(set(u["I"] + u["E"])) >= k}
    order = sorted(usage, key=lambda n: (-len(set(usage[n]["I"] + usage[n]["E"])), n.lower()))
    fig, ax = plt.subplots(figsize=(WIDTH, 0.32 * max(len(order), 1) + 0.8))
    y = list(range(len(order)))
    reuse = [len(usage[n]["E"]) for n in order]
    intro = [len(usage[n]["I"]) for n in order]
    ax.barh(y, reuse, height=0.62, color=SERIES[0], edgecolor="white", linewidth=1.5,
            label="Used as an existing dataset")
    ax.barh(y, intro, left=reuse, height=0.62, color=SERIES[1], edgecolor="white",
            linewidth=1.5, label="Introduced by the study")
    for yi, (r, i) in enumerate(zip(reuse, intro, strict=True)):
        ax.text(r + i + 0.08, yi, str(r + i), va="center", color=TEXT, fontsize=8.5)
    ax.set_yticks(y, order)
    ax.invert_yaxis()
    ax.xaxis.set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0, max([r + i for r, i in zip(reuse, intro, strict=True)] + [1]) * 1.15)
    ax.legend(loc="lower right")
    return fig


# -- bubble plots and heatmap -------------------------------------------------------------


def _bubble_size(n: int, nmax: int) -> float:
    return 0 if n == 0 else 80 + 900 * n / max(nmax, 1)  # marker area grows with the count


def bubble(data: MappingData, row: str, col: str, drop_empty_cols: bool = False) -> Figure:
    """One-sided bubble plot: rows x columns, a multi-valued study counts in every cell."""
    cells = data.cross(row, col)
    rows = list(FACETS[row].values)
    cols = list(FACETS[col].values)
    if drop_empty_cols:
        cols = [c for c in cols if any(cells[r][c] for r in rows)]
    nmax = max((len(cells[r][c]) for r in rows for c in cols), default=1)
    fig, ax = plt.subplots(figsize=(WIDTH, 0.42 * len(rows) + 1.4))
    for yi, r in enumerate(rows):
        for xi, c in enumerate(cols):
            n = len(cells[r][c])
            if n:
                ax.scatter(xi, yi, s=_bubble_size(n, nmax), color=SERIES[0],
                           edgecolors="white", linewidths=1.5, zorder=3)
                ax.text(xi, yi, str(n), ha="center", va="center", fontsize=8,
                        color="white" if n / nmax > 0.35 else TEXT, zorder=4)
    _bubble_axes(ax, rows, cols, row, col)
    ax.set_xticks(range(len(cols)), [FACETS[col].label(c) for c in cols],
                  rotation=35, ha="right")
    return fig


def _bubble_axes(ax, rows, cols, row, col) -> None:
    ax.set_yticks(range(len(rows)), [FACETS[row].label(r) for r in rows])
    ax.set_xlim(-0.6, len(cols) - 0.4)
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.set_axisbelow(True)
    ax.grid(True, color=GRID, linewidth=0.8)
    for side in ("left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)


def bubble_two_sided(data: MappingData, row: str, left: str, right: str) -> Figure:
    """Petersen-style map: one facet on the y axis, two facets side by side on the x axis
    (left and right of a divider), each cell a bubble with its study count."""
    rows = list(FACETS[row].values)
    lcols = list(FACETS[left].values)  # empty columns (e.g. Agentic) are findings too
    rcols = list(FACETS[right].values)
    lcells, rcells = data.cross(row, left), data.cross(row, right)
    nmax = max([len(lcells[r][c]) for r in rows for c in lcols]
               + [len(rcells[r][c]) for r in rows for c in rcols] + [1])
    xs_l = list(range(len(lcols)))
    gap = 1.0
    xs_r = [len(lcols) + gap + i for i in range(len(rcols))]
    fig, ax = plt.subplots(figsize=(WIDTH, 0.42 * len(rows) + 1.9))
    for cols, xs, cells, color in ((lcols, xs_l, lcells, SERIES[0]),
                                   (rcols, xs_r, rcells, SERIES[1])):
        for yi, r in enumerate(rows):
            for x, c in zip(xs, cols, strict=True):
                n = len(cells[r][c])
                if n:
                    ax.scatter(x, yi, s=_bubble_size(n, nmax), color=color,
                               edgecolors="white", linewidths=1.5, zorder=3)
                    ax.text(x, yi, str(n), ha="center", va="center", fontsize=8,
                            color=TEXT, zorder=4)
    ax.set_yticks(range(len(rows)), [FACETS[row].label(r) for r in rows])
    ax.set_xticks(xs_l + xs_r, [FACETS[left].label(c) for c in lcols]
                  + [FACETS[right].label(c) for c in rcols], rotation=40, ha="right")
    ax.set_xlim(-0.6, xs_r[-1] + 0.6)
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.axvline(len(lcols) - 1 + (gap + 1) / 2, color=TEXT_2, linewidth=0.8)
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)
    ax.text((xs_l[0] + xs_l[-1]) / 2, -0.9, FACETS[left].title, ha="center", va="bottom",
            fontweight="bold", color=TEXT)
    ax.text((xs_r[0] + xs_r[-1]) / 2, -0.9, FACETS[right].title, ha="center", va="bottom",
            fontweight="bold", color=TEXT)
    return fig


def heatmap(data: MappingData, row: str, col: str) -> Figure:
    """Counts of studies per pair of values, on a one-hue sequential ramp."""
    cells = data.cross(row, col)
    rows = list(FACETS[row].values)  # empty rows stay: a zero row is a gap in the map
    cols = list(FACETS[col].values)
    grid = [[len(cells[r][c]) for c in cols] for r in rows]
    vmax = max((v for line in grid for v in line), default=1)
    cmap = LinearSegmentedColormap.from_list("seq", ["#ffffff"] + SEQ)
    fig, ax = plt.subplots(figsize=(WIDTH, 0.38 * len(rows) + 1.3))
    ax.imshow(grid, cmap=cmap, vmin=0, vmax=vmax, aspect="auto")
    for yi, line in enumerate(grid):
        for xi, v in enumerate(line):
            ax.text(xi, yi, str(v), ha="center", va="center", fontsize=8.5,
                    color="white" if v / max(vmax, 1) > 0.55 else (TEXT if v else TEXT_2))
    ax.set_xticks(range(len(cols)), [_wrap(FACETS[col].label(c)) for c in cols])
    ax.set_yticks(range(len(rows)), [FACETS[row].label(r) for r in rows])
    ax.set_xticks([x - 0.5 for x in range(1, len(cols))], minor=True)
    ax.set_yticks([y - 0.5 for y in range(1, len(rows))], minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="both", length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    return fig


# -- registry ------------------------------------------------------------------------------

FIGURES: dict[str, Callable[[MappingData], Figure]] = {
    # RQ3 / MQ3: publication trend and venues
    "mapping_years": bar_years,
    "mapping_venue_type": lambda d: bar_facet(d, "venue_type", keep_zeros=False),
    # MQ1: AI strategies and feedback signals
    "mapping_ai_strategy": lambda d: bar_facet(
        d, "ai_strategy", extra={"Hybrid (2 or more strategies)": d.hybrid()}),
    "mapping_feedback_signals": lambda d: bar_facet(d, "feedback_signals"),
    # MQ2: granularity
    "mapping_granularity": lambda d: bar_facet(d, "granularity_level"),
    "mapping_scope": lambda d: bar_facet(d, "scope"),
    "mapping_input_domain": lambda d: bar_facet(d, "input_domain"),
    # MQ4: evaluation
    "mapping_formal_system": lambda d: bar_facet(d, "target_formal_system"),
    "mapping_evaluation_types": lambda d: bar_facet(d, "evaluation_types"),
    "mapping_human_in_the_loop": lambda d: bar_facet(d, "human_in_the_loop"),
    "mapping_datasets": bar_datasets,
    "mapping_model_access": lambda d: bar_facet(d, "model_access"),
    # Topic-independent classification (Petersen 5.1.3)
    "mapping_paper_type": lambda d: bar_facet(d, "paper_type"),
    "mapping_research_type": lambda d: bar_facet(d, "research_type", keep_zeros=False),
    # Maps (MQ1 x MQ2, MQ5 gaps)
    "mapping_bubble_granularity_strategy": lambda d: bubble(
        d, "granularity_level", "ai_strategy"),
    "mapping_bubble_two_sided": lambda d: bubble_two_sided(
        d, "granularity_level", "ai_strategy", "evaluation_types"),
    "mapping_heatmap_strategy_evaluation": lambda d: heatmap(
        d, "ai_strategy", "evaluation_types"),
}


def render_all(data: MappingData, formats: list[str], out_dir: Path,
               preview_dir: Path | None) -> list[Path]:
    from .prisma import prisma_flow

    _style()
    out_dir.mkdir(parents=True, exist_ok=True)
    if preview_dir:
        preview_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for name, make in {**FIGURES, "mapping_prisma_flow": prisma_flow}.items():
        fig = make(data)
        for fmt in formats:
            path = out_dir / f"{name}.{fmt}"
            fig.savefig(path, format=fmt)
            written.append(path)
        if preview_dir:
            fig.savefig(preview_dir / f"{name}.png", dpi=150)
        plt.close(fig)
    return written
