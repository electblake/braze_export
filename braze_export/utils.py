from __future__ import annotations

import re


def safe_filename(value: str) -> str:
    sanitized = re.sub(r"[^A-Za-z0-9._ -]", "_", value).strip()
    collapsed = re.sub(r"\s+", " ", sanitized)
    return collapsed[:120] or "untitled"

def format_exception_details(error: Exception) -> str:
    lines: list[str] = []
    seen: set[int] = set()
    current: BaseException | None = error
    depth = 0
    while current is not None and id(current) not in seen and depth < 8:
        seen.add(id(current))
        lines.append(f"{type(current).__name__}: {current}")
        response = getattr(current, "response", None)
        if response is not None:
            status_code = getattr(response, "status_code", None)
            if status_code is not None:
                lines.append(f"HTTP status: {status_code}")
            url = getattr(response, "url", None)
            if isinstance(url, str) and url:
                lines.append(f"URL: {url}")
            body = getattr(response, "text", None)
            if isinstance(body, str) and body:
                lines.append(f"Body: {' '.join(body.split())[:400]}")

        reason = getattr(current, "reason", None)
        if isinstance(reason, BaseException) and id(reason) not in seen:
            current = reason
        elif current.__cause__ is not None and id(current.__cause__) not in seen:
            current = current.__cause__
        elif current.__context__ is not None and id(current.__context__) not in seen:
            current = current.__context__
        else:
            current = None
        depth += 1
    return "\n".join(lines)
