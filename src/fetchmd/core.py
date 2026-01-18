from __future__ import annotations

import httpx
from readability import Document

ACCEPT_HEADER = (
    "text/markdown, text/plain;q=0.9, text/html;q=0.8, application/xhtml+xml;q=0.8, */*;q=0.7"
)
USER_AGENT = "fetchmd/0.1"


def _extract_readable_html(html: str) -> str:
    doc = Document(html)
    return doc.summary(html_partial=True)


def _convert_html_to_markdown(html: str) -> str:
    import html2text

    h = html2text.HTML2Text()
    h.body_width = 0
    return h.handle(html)


def _fetchmd(url: str, *, raw: bool) -> str:
    headers = {"Accept": ACCEPT_HEADER, "User-Agent": USER_AGENT}
    with httpx.Client(follow_redirects=True, headers=headers, timeout=10.0) as client:
        resp = client.get(url)
    resp.raise_for_status()
    content_type = resp.headers.get("content-type", "").split(";")[0].strip().lower()
    if content_type in {"text/markdown", "text/plain"}:
        return resp.text

    html = resp.text
    if raw:
        return _convert_html_to_markdown(html)

    try:
        html = _extract_readable_html(html)
    except Exception:
        html = resp.text

    return _convert_html_to_markdown(html)


def fetchmd(url: str) -> str:
    return _fetchmd(url, raw=False)
