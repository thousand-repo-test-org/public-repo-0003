"""HTTP client wrapper with exponential backoff and jitter."""

import random
import time
import urllib.error
import urllib.request

RETRYABLE_STATUS = {429, 500, 502, 503, 504}


class RetryPolicy:
    def __init__(self, max_attempts: int = 5, base_delay: float = 0.5, max_delay: float = 30.0):
        self.max_attempts = max_attempts
        self.base_delay = base_delay
        self.max_delay = max_delay

    def delay_for(self, attempt: int) -> float:
        delay = min(self.base_delay * (2 ** attempt), self.max_delay)
        return delay * (0.5 + random.random() / 2)


class RetryingClient:
    def __init__(self, policy: RetryPolicy | None = None, timeout: float = 10.0):
        self.policy = policy or RetryPolicy()
        self.timeout = timeout

    def get(self, url: str, headers: dict[str, str] | None = None) -> bytes:
        last_error: Exception | None = None
        for attempt in range(self.policy.max_attempts):
            request = urllib.request.Request(url, headers=headers or {})
            try:
                with urllib.request.urlopen(request, timeout=self.timeout) as resp:
                    return resp.read()
            except urllib.error.HTTPError as e:
                last_error = e
                if e.code not in RETRYABLE_STATUS:
                    raise
                retry_after = e.headers.get("Retry-After")
                if retry_after and retry_after.isdigit():
                    time.sleep(int(retry_after))
                    continue
            except urllib.error.URLError as e:
                last_error = e
            time.sleep(self.policy.delay_for(attempt))
        raise RuntimeError(f"request to {url} failed after {self.policy.max_attempts} attempts") from last_error
