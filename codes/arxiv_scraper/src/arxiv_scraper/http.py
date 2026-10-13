"""HTTP client with retries, timeouts and polite rate limiting."""

from __future__ import annotations

import time
from collections.abc import Mapping

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# arXiv asks for no more than one request every three seconds.
MIN_DELAY = 3.0


def user_agent(contact: str | None = None) -> str:
    """User-Agent string; arXiv asks automated clients to include a contact."""
    return f"arxiv-scraper/0.1 (mailto:{contact})" if contact else "arxiv-scraper/0.1"


class HttpClient:
    """Thin wrapper over ``requests.Session``.

    Retries transient failures (429/5xx, honoring ``Retry-After``) with
    exponential backoff and enforces a minimum delay between requests.
    """

    def __init__(
        self,
        *,
        timeout: tuple[float, float] = (10, 60),
        retries: int = 5,
        backoff: float = 1.0,
        delay: float = MIN_DELAY,
        contact: str | None = None,
    ) -> None:
        self.timeout = timeout
        self.delay = delay
        self._last_request = 0.0
        self.session = requests.Session()
        self.session.headers["User-Agent"] = user_agent(contact)
        retry = Retry(
            total=retries,
            backoff_factor=backoff,
            status_forcelist=(429, 500, 502, 503, 504),
            respect_retry_after_header=True,
        )
        adapter = HTTPAdapter(max_retries=retry)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

    def get(
        self, url: str, *, params: Mapping[str, str] | None = None, stream: bool = False
    ) -> requests.Response:
        """GET ``url``; raises ``requests.HTTPError`` on a 4xx/5xx response."""
        wait = self._last_request + self.delay - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        try:
            response = self.session.get(url, params=params, timeout=self.timeout, stream=stream)
        finally:
            self._last_request = time.monotonic()
        response.raise_for_status()
        return response

    def close(self) -> None:
        self.session.close()

    def __enter__(self) -> HttpClient:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()
