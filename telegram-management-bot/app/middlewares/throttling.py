"""Per-user rate limiting and duplicate callback execution prevention."""

from __future__ import annotations

import time
from collections import deque
from typing import Any, Awaitable, Callable


class ThrottlingError(RuntimeError):
    """Raised when a user exceeds request rate limits or double-submits a callback."""


class ThrottlingMiddleware:
    """Sliding-window rate limiter + callback debounce guard."""

    def __init__(self, requests_per_minute: int = 30, callback_debounce_seconds: float = 0.8) -> None:
        self._rpm = requests_per_minute
        self._debounce_seconds = callback_debounce_seconds
        self._windows: dict[int, deque[float]] = {}
        self._inflight_callbacks: dict[tuple[int, str], float] = {}

    def check_rate_limit(self, user_id: int) -> None:
        now = time.monotonic()
        dq = self._windows.setdefault(user_id, deque())
        while dq and now - dq[0] > 60.0:
            dq.popleft()
        if len(dq) >= self._rpm:
            raise ThrottlingError("Rate limit exceeded. Please wait a moment before sending more requests.")
        dq.append(now)

    def acquire_callback_guard(self, user_id: int, callback_data: str) -> None:
        now = time.monotonic()
        key = (user_id, callback_data)
        last = self._inflight_callbacks.get(key)
        if last is not None and (now - last) < self._debounce_seconds:
            raise ThrottlingError("Duplicate callback ignored while previous request is settling.")
        self._inflight_callbacks[key] = now

    async def __call__(
        self,
        handler: Callable[[Any, dict[str, Any]], Awaitable[Any]],
        event: Any,
        data: dict[str, Any],
    ) -> Any:
        from_user = getattr(event, "from_user", None)
        if from_user is not None:
            uid = int(from_user.id)
            self.check_rate_limit(uid)
            cb_data = getattr(event, "data", None)
            if isinstance(cb_data, str):
                self.acquire_callback_guard(uid, cb_data)
        return await handler(event, data)
