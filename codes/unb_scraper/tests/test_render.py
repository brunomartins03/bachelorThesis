from pathlib import Path

import pymupdf
import pytest

from repo_scraper.render import PageSelection, render_all, render_pdf


def _make_pdf(path: Path, pages: int) -> Path:
    doc = pymupdf.open()
    for i in range(pages):
        doc.new_page().insert_text((72, 72), f"page {i + 1}")
    doc.save(path)
    doc.close()
    return path


def test_selection_requires_exactly_one_mode() -> None:
    with pytest.raises(ValueError):
        PageSelection()
    with pytest.raises(ValueError):
        PageSelection(count=1, percent=10)


@pytest.mark.parametrize("kwargs", [{"count": 0}, {"percent": 0}, {"percent": 101}])
def test_selection_rejects_out_of_range(kwargs: dict[str, float]) -> None:
    with pytest.raises(ValueError):
        PageSelection(**kwargs)  # type: ignore[arg-type]


def test_resolve_count_is_capped_by_document_length() -> None:
    assert PageSelection(count=5).resolve(3) == 3
    assert PageSelection(count=2).resolve(10) == 2


def test_resolve_percent_rounds_up_with_minimum_one() -> None:
    assert PageSelection(percent=10).resolve(25) == 3
    assert PageSelection(percent=1).resolve(5) == 1
    assert PageSelection(percent=100).resolve(7) == 7


def test_render_pdf_writes_numbered_pngs(tmp_path: Path) -> None:
    pdf = _make_pdf(tmp_path / "a.pdf", 4)
    paths = render_pdf(pdf, tmp_path / "img", PageSelection(count=2), dpi=50)
    assert [p.name for p in paths] == ["page_001.png", "page_002.png"]
    assert all(p.read_bytes().startswith(b"\x89PNG") for p in paths)
    assert not list((tmp_path / "img").glob("*.part"))


def test_render_pdf_keeps_existing_images(tmp_path: Path) -> None:
    pdf = _make_pdf(tmp_path / "a.pdf", 2)
    (tmp_path / "img").mkdir()
    existing = tmp_path / "img" / "page_001.png"
    existing.write_bytes(b"sentinel")
    render_pdf(pdf, tmp_path / "img", PageSelection(count=2), dpi=50)
    assert existing.read_bytes() == b"sentinel"
    assert (tmp_path / "img" / "page_002.png").exists()


def test_render_all_groups_by_pdf_and_survives_bad_files(tmp_path: Path) -> None:
    pdfs = tmp_path / "pdfs"
    pdfs.mkdir()
    _make_pdf(pdfs / "good.pdf", 3)
    (pdfs / "bad.pdf").write_bytes(b"%PDF-broken")
    counts = render_all(pdfs, tmp_path / "images", PageSelection(percent=50), dpi=50)
    assert counts == {"rendered": 1, "render_error": 1}
    assert sorted(p.name for p in (tmp_path / "images" / "good").iterdir()) == [
        "page_001.png",
        "page_002.png",
    ]
