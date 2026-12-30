"""Pure-Python AI text sanitizer preserving semantic meaning."""

from __future__ import annotations

import re
from typing import Any


def sanitize_text(
    raw_text: str,
    *,
    strip_dashes: bool = True,
    strip_backslashes: bool = True,
    strip_markdown: bool = True,
    fix_quotes: bool = True,
    strip_hidden: bool = True,
) -> dict[str, Any]:
    if not raw_text:
        return {
            "cleaned": "",
            "dashes": 0,
            "backslashes": 0,
            "markdown": 0,
            "quotes": 0,
            "hidden": 0,
            "total": 0,
            "retention_pct": 100.0,
        }

    text = raw_text
    hidden = dashes = slashes = markdown = quotes = 0

    if strip_hidden:
        hidden_pat = re.compile(r"[\u200b\u200c\u200d\ufeff\u2060\u00a0\u202f]")
        hidden = len(hidden_pat.findall(text))
        text = re.sub(r"[\u200b\u200c\u200d\ufeff\u2060]", "", text)
        text = re.sub(r"[\u00a0\u202f]", " ", text)

    if fix_quotes:
        for bad, good in {"\u201c": '"', "\u201d": '"', "\u2018": "'", "\u2019": "'"}.items():
            quotes += text.count(bad)
            text = text.replace(bad, good)

    if strip_backslashes:
        esc = re.compile(r"\\([*_#`~\[\]()\-+.!>])")
        slashes += len(esc.findall(text))
        text = esc.sub(r"\1", text)
        stray = re.compile(r"\\+")
        slashes += len(stray.findall(text))
        text = stray.sub("", text)

    if strip_markdown:
        for pat, repl in [
            (re.compile(r"(?m)^\s*(?:[-*_]\s*){3,}$"), ""),
            (re.compile(r"(?m)^\s{0,3}#{1,6}\s+"), ""),
            (re.compile(r"\*\*\*(.+?)\*\*\*"), r"\1"),
            (re.compile(r"\*\*(.+?)\*\*"), r"\1"),
            (re.compile(r"__(.+?)__"), r"\1"),
            (re.compile(r"(?<!\w)\*(?!\s)(.+?)(?<!\s)\*(?!\w)"), r"\1"),
            (re.compile(r"`([^`]+)`"), r"\1"),
        ]:
            markdown += len(pat.findall(text))
            text = pat.sub(repl, text)

    if strip_dashes:
        dash_pat = re.compile(r"\s*[—–]\s*|\s+--+\s+")
        dashes = len(dash_pat.findall(text))
        text = dash_pat.sub(", ", text)

    text = re.sub(r",\s*,+", ", ", text)
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    cleaned = "\n".join(line.strip() for line in text.splitlines()).strip()

    orig_words = set(re.findall(r"[a-zA-Z0-9']+", raw_text.lower()))
    new_words = set(re.findall(r"[a-zA-Z0-9']+", cleaned.lower()))
    retention = round((len(orig_words & new_words) / len(orig_words)) * 100.0, 1) if orig_words else 100.0

    return {
        "cleaned": cleaned,
        "dashes": dashes,
        "backslashes": slashes,
        "markdown": markdown,
        "quotes": quotes,
        "hidden": hidden,
        "total": dashes + slashes + markdown + quotes + hidden,
        "retention_pct": retention,
    }
