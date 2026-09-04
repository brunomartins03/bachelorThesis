import pytest
import requests
import responses
from requests.adapters import HTTPAdapter

from repo_scraper.http import HttpClient


@responses.activate
def test_get_sends_user_agent() -> None:
    responses.add(responses.GET, "https://x.example/", body="ok")
    with HttpClient(delay=0, retries=0, user_agent="ua-test") as client:
        assert client.get("https://x.example/").text == "ok"
    assert responses.calls[0].request.headers["User-Agent"] == "ua-test"


@responses.activate
def test_get_raises_on_http_error() -> None:
    responses.add(responses.GET, "https://x.example/", status=404)
    with HttpClient(delay=0, retries=0) as client, pytest.raises(requests.HTTPError):
        client.get("https://x.example/")


def test_retry_policy_covers_rate_limits() -> None:
    with HttpClient(retries=3) as client:
        adapter = client.session.get_adapter("https://x.example/")
        assert isinstance(adapter, HTTPAdapter)
        retry = adapter.max_retries
        assert 429 in retry.status_forcelist
        assert retry.total == 3
