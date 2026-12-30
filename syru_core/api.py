"""HTTP client with retry logic."""
import time
from typing import Any, Dict, Optional

import requests

from .config import ENDPOINTS, DEFAULT_TIMEOUT, MAX_RETRIES, RETRY_DELAY


class ApiError(Exception):
    """Raised when API call fails."""


class ApiClient:
    def __init__(self, timeout: int = DEFAULT_TIMEOUT, retries: int = MAX_RETRIES):
        self.timeout = timeout
        self.retries = retries
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "SYRU-INFO-HUNTER/1.0",
            "Accept": "application/json",
        })

    def _request(self, url: str) -> Dict[str, Any]:
        last_exc: Optional[Exception] = None
        for attempt in range(1, self.retries + 1):
            try:
                r = self.session.get(url, timeout=self.timeout)
                r.raise_for_status()
                return r.json()
            except requests.exceptions.Timeout as e:
                last_exc = e
            except requests.exceptions.ConnectionError as e:
                last_exc = e
            except requests.exceptions.HTTPError as e:
                status = getattr(e.response, "status_code", 0)
                if 400 <= status < 500:
                    body = (e.response.text or "")[:200]
                    raise ApiError(f"HTTP {status}: {body}")
                last_exc = e
            except ValueError as e:
                raise ApiError(f"Invalid JSON: {e}")
            if attempt < self.retries:
                time.sleep(RETRY_DELAY)
        raise ApiError(f"Failed after {self.retries} attempts: {last_exc}")

    def fetch(self, endpoint: str, query: str) -> Dict[str, Any]:
        if endpoint not in ENDPOINTS:
            raise ApiError(f"Unknown endpoint: {endpoint}")
        return self._request(ENDPOINTS[endpoint].format(q=query))

    def fetch_tg(self, query: str) -> Dict[str, Any]:
        return self.fetch("tg", query)

    def fetch_num(self, query: str) -> Dict[str, Any]:
        return self.fetch("num", query)
