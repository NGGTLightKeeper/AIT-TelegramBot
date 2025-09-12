# Copyright NGGT.LightKeeper. All Rights Reserved.

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

_LOCALES = {}
for lang in ("en", "ru"):
    path = BASE_DIR / "locales" / f"{lang}.json"
    with open(path, "r", encoding="utf-8") as f:
        _LOCALES[lang] = json.load(f)

def translate(lang: str, key: str) -> str:
    """Return translated string for given key and language."""
    return str(_LOCALES.get(lang, _LOCALES["en"]).get(key, key))
