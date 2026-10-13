import pytest

from arxiv_scraper.identifiers import ArxivId, InvalidArxivId


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("2401.12345", ArxivId("2401.12345")),
        ("0704.0001v3", ArxivId("0704.0001", 3)),
        ("math/0501001", ArxivId("math/0501001")),
        ("hep-th/9901001v2", ArxivId("hep-th/9901001", 2)),
        ("math.AG/0601001", ArxivId("math.AG/0601001")),
        ("arXiv:1706.03762v7", ArxivId("1706.03762", 7)),
        ("  1706.03762\n", ArxivId("1706.03762")),
        ("http://arxiv.org/abs/2610.13939v1", ArxivId("2610.13939", 1)),
        ("https://arxiv.org/abs/math/0211159v1", ArxivId("math/0211159", 1)),
        ("https://arxiv.org/pdf/1706.03762v2.pdf", ArxivId("1706.03762", 2)),
    ],
)
def test_parse(text: str, expected: ArxivId) -> None:
    assert ArxivId.parse(text) == expected


@pytest.mark.parametrize(
    "text", ["", "not an id", "2401.123", "1706.03762v0", "../etc/passwd", "math/05010011"]
)
def test_parse_rejects_invalid(text: str) -> None:
    with pytest.raises(InvalidArxivId):
        ArxivId.parse(text)


def test_str_round_trips() -> None:
    assert str(ArxivId.parse("math/0501001v2")) == "math/0501001v2"
    assert str(ArxivId.parse("2401.12345")) == "2401.12345"


def test_safe_name_has_no_path_separator() -> None:
    assert ArxivId("math/0501001", 2).safe_name == "math_0501001v2"
    assert ArxivId("2401.12345").safe_name == "2401.12345"


def test_with_version() -> None:
    assert ArxivId("2401.12345", 1).with_version(None) == ArxivId("2401.12345")
