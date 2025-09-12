# Copyright NGGT.LightKeeper. All Rights Reserved.

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

_LOCALES = {}
for file in (BASE_DIR / "locales").glob("*.json"):
    lang = file.stem
    with open(file, "r", encoding="utf-8") as f:
        _LOCALES[lang] = json.load(f)

def translate(lang: str, key: str) -> str:
    """Return translated string for given key and language."""
    return str(_LOCALES.get(lang, _LOCALES["en"]).get(key, key))
