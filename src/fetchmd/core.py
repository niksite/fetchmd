from __future__ import annotations

import httpx

ACCEPT_HEADER = (
    "text/markdown, text/plain;q=0.9, text/html;q=0.8, application/xhtml+xml;q=0.8, */*;q=0.7"
)
USER_AGENT = "fetchmd/0.1"


def fetchmd(url: str) -> str:
    headers = {"Accept": ACCEPT_HEADER, "User-Agent": USER_AGENT}
    with httpx.Client(follow_redirects=True, headers=headers, timeout=10.0) as client:
        resp = client.get(url)
    resp.raise_for_status()
    content_type = resp.headers.get("content-type", "").split(";")[0].strip().lower()
    if content_type in {"text/markdown", "text/plain"}:
        return resp.text
    raise NotImplementedError("HTML handling not implemented yet")
