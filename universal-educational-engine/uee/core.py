from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


def load_json(path: str | Path) -> Any:
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_json(data: Any, path: str | Path) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def normalize_text(value: str) -> str:
    value = value.casefold().strip()
    value = re.sub(r"\s+", " ", value)
    value = re.sub(r"[\u064B-\u065F\u0670]", "", value)
    return value


def tokenize(value: str) -> list[str]:
    return re.findall(r"[\u0600-\u06FF]+|[A-Za-z0-9]+", normalize_text(value))


def page_numbers(source: dict[str, Any]) -> set[int]:
    return {
        int(page["page"])
        for page in source.get("pages", [])
        if isinstance(page, dict) and str(page.get("page", "")).isdigit()
    }
