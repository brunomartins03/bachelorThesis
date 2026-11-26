from pathlib import Path
from typing import Any

import pytest
from conftest import StubChecker

from autoformalizer import search
from autoformalizer.search import MathlibSearch, parse_leansearch, parse_loogle

LOOGLE = {
    "count": 2,
    "hits": [
        {"name": "IsCyclic", "type": " (G : Type u_2) [Pow G ℤ] : Prop", "doc": "A group..."},
        {"name": "bad_new_name", "type": " : True", "doc": None},
    ],
}
LEANSEARCH = [
    [
        {
            "result": {
                "name": ["Nat", "Prime"],
                "type": "ℕ → Prop",
                "docstring": None,
                "informal_description": "A natural number $p$ is prime if ...",
            },
            "distance": 0.26,
        }
    ]
]


def test_parsers() -> None:
    hits, err = parse_loogle(LOOGLE)
    assert err == "" and hits[0].statement == "IsCyclic (G : Type u_2) [Pow G ℤ] : Prop"
    assert parse_loogle({"error": "<input>:1:7: expected end of input"}) == (
        [],
        "<input>:1:7: expected end of input",
    )
    (hit,), _ = parse_leansearch(LEANSEARCH)
    assert (hit.name, hit.statement) == ("Nat.Prime", "Nat.Prime : ℕ → Prop")
    assert hit.render().endswith("-- A natural number $p$ is prime if ...")


def test_filter_and_cache(
    tmp_path: Path, stub_checker: StubChecker, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls: list[str] = []

    def fake_fetch(url: str, payload: Any = None, timeout: float = 30.0) -> Any:
        calls.append(url)
        return LOOGLE

    monkeypatch.setattr(search, "_fetch", fake_fetch)
    s = MathlibSearch(stub_checker, tmp_path)
    r = s.loogle("IsCyclic")
    assert [h.name for h in r.hits] == ["IsCyclic"] and r.dropped == 1
    assert stub_checker.texts[0].endswith("#check @IsCyclic\n#check @bad_new_name\n")
    r2 = s.loogle(" IsCyclic ")  # same query after strip: cache hit, no new fetch or Lean check
    assert r2.to_dict() == r.to_dict() and len(calls) == 1 and len(stub_checker.texts) == 1


def test_errors_are_returned_as_text(
    tmp_path: Path, stub_checker: StubChecker, monkeypatch: pytest.MonkeyPatch
) -> None:
    def broken(url: str, payload: Any = None, timeout: float = 30.0) -> Any:
        raise OSError("network down")

    monkeypatch.setattr(search, "_fetch", broken)
    r = MathlibSearch(stub_checker, tmp_path).leansearch("primes")
    assert r.error == "request failed (OSError)" and r.render().startswith("leansearch error")
    assert not list(tmp_path.rglob("*.json"))  # failures are not cached
