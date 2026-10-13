import gzip
import io
import tarfile
from pathlib import Path

import pytest

from arxiv_scraper.source import SourceError, find_main_tex, unpack

MAIN = b"\\documentclass{amsart}\n\\begin{document}\n\\input{intro}\n\\end{document}\n"


def make_tar(path: Path, files: dict[str, bytes], *, compress: bool = True) -> Path:
    with tarfile.open(path, "w:gz" if compress else "w") as tar:
        for name, data in files.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
    return path


def write_tree(root: Path, files: dict[str, bytes]) -> Path:
    for name, data in files.items():
        target = root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    return root


@pytest.mark.parametrize("compress", [True, False])
def test_unpack_tarball(tmp_path: Path, compress: bool) -> None:
    files = {"main.tex": MAIN, "sections/intro.tex": b"Hello", "fig.png": b"\x89PNG\0"}
    archive = make_tar(tmp_path / "a.src", files, compress=compress)

    assert unpack(archive, tmp_path / "out") == "tar"

    assert (tmp_path / "out" / "main.tex").read_bytes() == MAIN
    assert (tmp_path / "out" / "sections" / "intro.tex").read_bytes() == b"Hello"
    assert (tmp_path / "out" / "fig.png").exists()
    assert not (tmp_path / "out.part").exists()


def test_unpack_single_gzipped_tex(tmp_path: Path) -> None:
    archive = tmp_path / "a.src"
    archive.write_bytes(gzip.compress(MAIN))
    assert unpack(archive, tmp_path / "out") == "tex"
    assert (tmp_path / "out" / "main.tex").read_bytes() == MAIN


def test_unpack_single_plain_tex(tmp_path: Path) -> None:
    archive = tmp_path / "a.src"
    archive.write_bytes(MAIN)
    assert unpack(archive, tmp_path / "out") == "tex"
    assert (tmp_path / "out" / "main.tex").read_bytes() == MAIN


@pytest.mark.parametrize(
    ("content", "expected"),
    [
        (b"%PDF-1.5 binary", "pdf"),
        (gzip.compress(b"%PDF-1.5 binary"), "pdf"),
        (b"PK\x03\x04\0\0docx", "other"),
        (b"%!PS-Adobe-2.0", "other"),
        (b"<!DOCTYPE html><html></html>", "other"),
    ],
)
def test_unpack_without_tex_creates_nothing(tmp_path: Path, content: bytes, expected: str) -> None:
    archive = tmp_path / "a.src"
    archive.write_bytes(content)
    assert unpack(archive, tmp_path / "out") == expected
    assert not (tmp_path / "out").exists()


def test_unpack_replaces_a_previous_extraction(tmp_path: Path) -> None:
    write_tree(tmp_path / "out", {"stale.tex": b"old"})
    archive = make_tar(tmp_path / "a.src", {"main.tex": MAIN})
    unpack(archive, tmp_path / "out")
    assert sorted(p.name for p in (tmp_path / "out").iterdir()) == ["main.tex"]


def test_unpack_skips_members_escaping_the_destination(tmp_path: Path) -> None:
    archive = make_tar(tmp_path / "a.src", {"../evil.tex": b"x", "main.tex": MAIN})
    dest = tmp_path / "nested" / "out"

    assert unpack(archive, dest) == "tar"

    assert (dest / "main.tex").exists()
    assert not (tmp_path / "nested" / "evil.tex").exists()


def test_unpack_skips_links_pointing_outside(tmp_path: Path) -> None:
    archive = tmp_path / "a.src"
    with tarfile.open(archive, "w:gz") as tar:
        link = tarfile.TarInfo("passwd")
        link.type = tarfile.SYMTYPE
        link.linkname = "/etc/passwd"
        tar.addfile(link)
    unpack(archive, tmp_path / "out")
    assert not (tmp_path / "out" / "passwd").exists()


def test_unpack_rejects_oversized_tarball(tmp_path: Path) -> None:
    archive = make_tar(tmp_path / "a.src", {"a.tex": b"x" * 600, "b.tex": b"x" * 600})
    with pytest.raises(SourceError, match="more than"):
        unpack(archive, tmp_path / "out", max_bytes=1000)
    assert not (tmp_path / "out").exists()
    assert not (tmp_path / "out.part").exists()


def test_unpack_rejects_oversized_single_file(tmp_path: Path) -> None:
    archive = tmp_path / "a.src"
    archive.write_bytes(gzip.compress(b"x" * 2000))
    with pytest.raises(SourceError, match="more than"):
        unpack(archive, tmp_path / "out", max_bytes=1000)


def test_unpack_rejects_truncated_gzip(tmp_path: Path) -> None:
    archive = tmp_path / "a.src"
    archive.write_bytes(gzip.compress(MAIN * 50)[:40])
    with pytest.raises(SourceError, match="Corrupt"):
        unpack(archive, tmp_path / "out")


def test_main_tex_is_the_file_with_a_document_class(tmp_path: Path) -> None:
    root = write_tree(tmp_path, {"paper.tex": MAIN, "intro.tex": b"Some long text " * 100})
    assert find_main_tex(root) == "paper.tex"


def test_main_tex_can_be_in_a_subdirectory(tmp_path: Path) -> None:
    root = write_tree(tmp_path, {"src/Paper.TEX": MAIN, "macros.tex": b"\\newcommand{\\R}{}"})
    assert find_main_tex(root) == "src/Paper.TEX"


def test_main_tex_prefers_a_file_with_a_document_body(tmp_path: Path) -> None:
    template = b"\\documentclass{article}\n% a class demo without a body\n" + b"x" * 500
    root = write_tree(tmp_path, {"template.tex": template, "paper.tex": MAIN})
    assert find_main_tex(root) == "paper.tex"


def test_main_tex_prefers_the_largest_of_equal_candidates(tmp_path: Path) -> None:
    root = write_tree(tmp_path, {"paper.tex": MAIN + b"text" * 100, "response.tex": MAIN})
    assert find_main_tex(root) == "paper.tex"


def test_main_tex_ignores_a_commented_out_document_class(tmp_path: Path) -> None:
    files = {"a.tex": b"% \\documentclass{article}\ntext", "b.tex": MAIN}
    assert find_main_tex(write_tree(tmp_path, files)) == "b.tex"


def test_main_tex_accepts_a_lone_plain_tex_file(tmp_path: Path) -> None:
    root = write_tree(
        tmp_path, {"paper.tex": b"\\magnification=1200\nHello\\bye", "fig.eps": b"%!"}
    )
    assert find_main_tex(root) == "paper.tex"


def test_main_tex_is_none_when_unclear(tmp_path: Path) -> None:
    assert find_main_tex(write_tree(tmp_path / "a", {"a.tex": b"a", "b.tex": b"b"})) is None
    assert find_main_tex(write_tree(tmp_path / "b", {"index.html": b"<html>"})) is None
