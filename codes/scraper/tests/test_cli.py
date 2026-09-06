import pytest

from repo_scraper.cli import build_parser


def test_defaults() -> None:
    args = build_parser().parse_args(["https://r.example/browse"])
    assert args.out_dir.name == "data"
    assert args.column == []
    assert not args.metadata_only


def test_column_override_parsed() -> None:
    args = build_parser().parse_args(["u", "--column", "authors=t9"])
    assert args.column == [("authors", "t9")]


def test_column_override_rejects_unknown_field() -> None:
    with pytest.raises(SystemExit):
        build_parser().parse_args(["u", "--column", "bogus=t1"])
