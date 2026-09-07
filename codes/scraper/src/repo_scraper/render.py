"""Render the first pages of PDFs to images."""

from __future__ import annotations

import logging
import math
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import pymupdf

log = logging.getLogger(__name__)


@dataclass(frozen=True)
class PageSelection:
    """How many leading pages to render: a fixed ``count`` or a ``percent`` of the document."""

    count: int | None = None
    percent: float | None = None

    def __post_init__(self) -> None:
        if (self.count is None) == (self.percent is None):
            raise ValueError("specify exactly one of count or percent")
        if self.count is not None and self.count < 1:
            raise ValueError("count must be >= 1")
        if self.percent is not None and not 0 < self.percent <= 100:
            raise ValueError("percent must be in (0, 100]")

    def resolve(self, total_pages: int) -> int:
        """Number of pages to render for a document of ``total_pages`` (at least 1)."""
        if self.count is not None:
            wanted = self.count
        else:
            assert self.percent is not None
            wanted = math.ceil(total_pages * self.percent / 100)
        return max(1, min(wanted, total_pages))


def render_pdf(pdf: Path, out_dir: Path, selection: PageSelection, dpi: int = 150) -> list[Path]:
    """Render the selected leading pages of ``pdf`` as PNGs in ``out_dir``.

    Files are named ``page_001.png``, ``page_002.png``, ... and existing ones are
    kept, so re-running is cheap. Each image is written atomically.

    Raises:
        pymupdf.FileDataError: ``pdf`` is corrupt or not a PDF.
    """
    with pymupdf.open(pdf) as doc:
        if doc.page_count == 0:
            return []
        n = selection.resolve(doc.page_count)
        width = max(3, len(str(n)))
        paths = [out_dir / f"page_{i + 1:0{width}d}.png" for i in range(n)]
        for i, path in enumerate(paths):
            if path.exists():
                continue
            out_dir.mkdir(parents=True, exist_ok=True)
            part = path.with_name(path.name + ".part")
            try:
                doc[i].get_pixmap(dpi=dpi).save(part, output="png")
                part.replace(path)
            finally:
                part.unlink(missing_ok=True)
    return paths


def render_all(
    pdf_dir: Path, image_dir: Path, selection: PageSelection, dpi: int = 150
) -> Counter[str]:
    """Render every PDF in ``pdf_dir`` into ``image_dir/<pdf stem>/``.

    Returns counts of ``rendered`` and ``render_error`` PDFs. A bad PDF is logged
    and skipped rather than aborting the batch.
    """
    counts: Counter[str] = Counter()
    for pdf in sorted(pdf_dir.glob("*.pdf")):
        try:
            render_pdf(pdf, image_dir / pdf.stem, selection, dpi)
            counts["rendered"] += 1
        except (pymupdf.FileDataError, OSError, RuntimeError) as exc:
            log.warning("Could not render %s: %s", pdf.name, exc)
            counts["render_error"] += 1
    return counts
