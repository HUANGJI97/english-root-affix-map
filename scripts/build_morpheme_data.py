#!/usr/bin/env python3
"""Normalize the Morpheme Dataset for the static English morpheme page."""

from __future__ import annotations

import collections
import json
import re
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data"
RAW_PATH = DATA_DIR / "morphemes.raw.json"
NORMALIZED_PATH = DATA_DIR / "morphemes.normalized.json"
SOURCE_URL = "https://raw.githubusercontent.com/colingoldberg/morphemes/master/data/morphemes.json"
SOURCE_META = {
    "name": "Morpheme Dataset",
    "author": "Colin Goldberg",
    "url": "https://colingoldberg.github.io/morphemes/morpheme/dataset/2019/06/03/morpheme-dataset.html",
    "repository": "https://github.com/colingoldberg/morphemes",
    "license": "MIT",
    "sourceFile": SOURCE_URL,
}

LOC_TO_TYPE = {
    "prefix": "prefix",
    "embedded": "root",
    "suffix": "suffix",
}


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "morpheme"


def load_raw() -> dict:
    if not RAW_PATH.exists():
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(SOURCE_URL, RAW_PATH)
    return json.loads(RAW_PATH.read_text(encoding="utf-8"))


def normalize(raw: dict) -> list[dict]:
    items: list[dict] = []

    for key, entry in raw.items():
        forms = entry.get("forms", [])
        if not forms:
            continue

        loc_counts = collections.Counter(form.get("loc", "embedded") for form in forms)
        primary_loc = loc_counts.most_common(1)[0][0]
        item_type = LOC_TO_TYPE.get(primary_loc, "root")
        normalized_forms = []
        for form in forms:
            normalized_forms.append(
                {
                    "root": form.get("root", ""),
                    "form": form.get("form", ""),
                    "loc": LOC_TO_TYPE.get(form.get("loc", ""), item_type),
                }
            )

        display_name = " / ".join(
            form.get("root") or form.get("form") for form in normalized_forms
        )
        meaning = "; ".join(entry.get("meaning", [])).strip() or "未提供释义"
        examples = list(dict.fromkeys(word for word in entry.get("examples", []) if word))
        letters = re.findall(r"[A-Za-z]", display_name)

        items.append(
            {
                "id": f"morpheme-{slugify(key)}",
                "type": item_type,
                "name": display_name,
                "meaning": meaning,
                "origin": (entry.get("origin") or "").strip(),
                "etymology": (entry.get("etymology") or "").strip(),
                "theme": (entry.get("theme") or "").strip(),
                "examples": examples[:8],
                "forms": normalized_forms,
                "letter": letters[0].upper() if letters else "#",
            }
        )

    items.sort(key=lambda item: (item["letter"], item["name"].lower(), item["type"]))
    return items


def main() -> None:
    raw = load_raw()
    items = normalize(raw)
    payload = {"source": SOURCE_META, "count": len(items), "items": items}
    NORMALIZED_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    print(f"Wrote {len(items)} items to {NORMALIZED_PATH}")


if __name__ == "__main__":
    main()
