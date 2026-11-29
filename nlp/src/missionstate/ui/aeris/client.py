"""HTTP client for the AERIS frontend. The UI never touches mission state except through the API."""

import os
from typing import Any

import httpx


class ApiError(Exception):
    """Backend unreachable, slow, or returned an error. ``kind`` is for the operator-facing message."""

    def __init__(self, kind: str, detail: str) -> None:
        super().__init__(f"{kind}: {detail}")
        self.kind, self.detail = kind, detail


class Api:
    def __init__(self, base: str | None = None, read_timeout_s: float | None = None) -> None:
        self.base = (base or os.environ.get("MISSIONSTATE_API", "http://127.0.0.1:8000")).rstrip(
            "/"
        )
        read = read_timeout_s or float(os.environ.get("MISSIONSTATE_UI_TIMEOUT_S", "240"))
        self.timeout = httpx.Timeout(10.0, read=read)

    def _call(self, method: str, path: str, **kw: Any) -> Any:
        try:
            r = httpx.request(method, f"{self.base}{path}", timeout=self.timeout, **kw)
        except httpx.ConnectError as err:
            raise ApiError("unreachable", f"cannot connect to the API at {self.base}") from err
        except httpx.TimeoutException as err:
            raise ApiError(
                "timeout",
                "the backend did not answer in time; the instruction may still be processing",
            ) from err
        except httpx.HTTPError as err:
            raise ApiError("network", f"{type(err).__name__}: {err}") from err
        if r.status_code >= 400:
            try:
                detail = r.json().get("detail", r.text)
            except ValueError:
                detail = r.text
            raise ApiError("http", f"{r.status_code}: {str(detail)[:300]}")
        try:
            return r.json()
        except ValueError as err:
            raise ApiError("invalid", "backend returned a non-JSON response") from err

    def health(self) -> dict[str, Any]:
        return self._call("GET", "/health")  # type: ignore[no-any-return]

    def sessions(self) -> list[str]:
        return self._call("GET", "/sessions")  # type: ignore[no-any-return]

    def create_session(self) -> dict[str, Any]:
        return self._call("POST", "/sessions")  # type: ignore[no-any-return]

    def context(self, sid: str) -> dict[str, Any]:
        return self._call("GET", f"/sessions/{sid}/context")  # type: ignore[no-any-return]

    def state(self, sid: str, version: int | None = None) -> dict[str, Any]:
        params = {} if version is None else {"version": version}
        return self._call("GET", f"/sessions/{sid}/state", params=params)  # type: ignore[no-any-return]

    def history(self, sid: str) -> list[dict[str, Any]]:
        return self._call("GET", f"/sessions/{sid}/history")  # type: ignore[no-any-return]

    def submit(
        self,
        sid: str,
        text: str,
        source: str = "text",
        raw_transcript: str | None = None,
        idempotency_key: str | None = None,
    ) -> dict[str, Any]:
        body = {"text": text, "input_source": source, "raw_transcript": raw_transcript}
        headers = {"Idempotency-Key": idempotency_key} if idempotency_key else {}
        return self._call("POST", f"/sessions/{sid}/instructions", json=body, headers=headers)  # type: ignore[no-any-return]
