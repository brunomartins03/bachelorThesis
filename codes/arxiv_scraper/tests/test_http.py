import pytest
import requests
import responses
from requests.adapters import HTTPAdapter

from arxiv_scraper.http import HttpClient


@responses.activate
def test_get_sends_contact_in_user_agent() -> None:
    responses.add(responses.GET, "https://x.example/", body="ok")
    with HttpClient(delay=0, retries=0, contact="me@x.example") as client:
        assert client.get("https://x.example/").text == "ok"
    assert "mailto:me@x.example" in responses.calls[0].request.headers["User-Agent"]


@responses.activate
def test_get_encodes_params() -> None:
    responses.add(responses.GET, "https://x.example/", body="ok")
    with HttpClient(delay=0, retries=0) as client:
        client.get("https://x.example/", params={"q": "a b"})
    assert responses.calls[0].request.url == "https://x.example/?q=a+b"


@responses.activate
def test_get_raises_on_http_error() -> None:
    responses.add(responses.GET, "https://x.example/", status=404)
    with HttpClient(delay=0, retries=0) as client, pytest.raises(requests.HTTPError):
        client.get("https://x.example/")


@responses.activate
def test_delay_is_enforced_between_requests(monkeypatch: pytest.MonkeyPatch) -> None:
    slept: list[float] = []
    monkeypatch.setattr("arxiv_scraper.http.time.sleep", slept.append)
    responses.add(responses.GET, "https://x.example/", body="ok")
    with HttpClient(delay=30, retries=0) as client:
        client.get("https://x.example/")
        client.get("https://x.example/")
    assert len(slept) == 1
    assert 29 < slept[0] <= 30


def test_retry_policy_covers_rate_limits() -> None:
    with HttpClient(retries=3) as client:
        adapter = client.session.get_adapter("https://x.example/")
        assert isinstance(adapter, HTTPAdapter)
        retry = adapter.max_retries
        assert 429 in retry.status_forcelist
        assert retry.total == 3
