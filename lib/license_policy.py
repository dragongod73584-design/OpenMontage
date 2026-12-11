"""Политика лицензий для публикации.

Правила:
  - права проверяются на уровне КОНКРЕТНОГО файла (каждый ассет несёт provenance);
  - Archive.org НЕ считается автоматически Public Domain: строка
    «Public Domain / CC (archive.org — verify per item)» = НЕИЗВЕСТНО, пока
    лицензия конкретного item не подтверждена;
  - неизвестные права БЛОКИРУЮТ publish QA;
  - сохраняются автор, URL, конкретная лицензия и требования атрибуции.
"""

from __future__ import annotations

from typing import Any

# Явно известные и разрешённые для публикации лицензии (по подстрокам, lower).
KNOWN_ALLOWED = {
    "public domain": "Public Domain",
    "cc0": "CC0",
    "cc by 4.0": "CC BY 4.0",
    "cc by-sa 4.0": "CC BY-SA 4.0",
    "cc by 2.0": "CC BY 2.0",
    "cc by-sa 2.0": "CC BY-SA 2.0",
    "cc by 3.0": "CC BY 3.0",
    "cc by-sa 3.0": "CC BY-SA 3.0",
    "generated locally": "Generated locally",
    "own work": "Own work",
}

# Ограничения, несовместимые с публикацией (или требующие решения человека).
RESTRICTED_MARKERS = {
    "non-commercial": "некоммерческая лицензия",
    "noncommercial": "некоммерческая лицензия",
    "nc": "NC-ограничение",
    "no derivatives": "запрет производных",
    "nd": "ND-ограничение",
    "editorial only": "только редакционное использование",
}

# Маркеры неопределённости: лицензия требует проверки per item.
UNCERTAIN_MARKERS = ("verify", "check", "unknown", "see item", "per item", "unclear", "?")

ATTRIBUTION_MARKERS = ("cc by", "cc-by", "attribution", "share-alike", "share alike")


def classify_license(provenance: dict[str, Any] | None) -> dict[str, Any]:
    """Классифицирует права одного файла.

    Возвращает {"status": "known"|"unknown"|"restricted", "normalized": str,
    "attribution_required": bool, "reasons": [str]}.
    """
    if not isinstance(provenance, dict):
        return {"status": "unknown", "normalized": "", "attribution_required": False,
                "reasons": ["provenance отсутствует"]}
    raw = str(provenance.get("license") or "").strip()
    text = raw.lower()
    if not text:
        return {"status": "unknown", "normalized": "", "attribution_required": False,
                "reasons": ["лицензия не указана"]}

    reasons: list[str] = []
    # Сначала ограничения.
    for marker, reason in RESTRICTED_MARKERS.items():
        if marker in text:
            if marker in ("nc", "nd"):
                # короткие маркеры только как отдельные слова
                import re
                if not re.search(rf"\b{marker}\b", text):
                    continue
            reasons.append(reason)
    if reasons:
        return {"status": "restricted", "normalized": raw,
                "attribution_required": True, "reasons": reasons}

    # Затем неопределённость (важнее упоминания PD).
    if any(m in text for m in UNCERTAIN_MARKERS):
        return {"status": "unknown", "normalized": raw, "attribution_required": True,
                "reasons": ["лицензия требует проверки на уровне конкретного файла"]}

    for marker, normalized in KNOWN_ALLOWED.items():
        if marker in text:
            return {
                "status": "known",
                "normalized": normalized,
                "attribution_required": any(a in text for a in ATTRIBUTION_MARKERS),
                "reasons": [],
            }
    return {"status": "unknown", "normalized": raw, "attribution_required": True,
            "reasons": [f"лицензия не распознана: {raw!r}"]}


def publish_rights_gate(assets: list[dict[str, Any]]) -> dict[str, Any]:
    """Проверка прав всех ассетов перед публикацией.

    Возвращает {"allowed": bool, "unknown": [...], "restricted": [...],
    "attribution": [...], "reasons": [...]}.
    """
    unknown: list[str] = []
    restricted: list[str] = []
    attribution: list[dict[str, str]] = []
    for asset in assets or []:
        aid = str(asset.get("id", "?"))
        info = classify_license(asset.get("provenance") or asset)
        if info["status"] == "unknown":
            unknown.append(aid)
        elif info["status"] == "restricted":
            restricted.append(aid)
        if info["attribution_required"] and info["status"] == "known":
            prov = asset.get("provenance") or asset
            attribution.append({
                "asset_id": aid,
                "creator": str(prov.get("creator") or ""),
                "url": str(prov.get("url") or ""),
                "license": info["normalized"],
            })
    reasons: list[str] = []
    if unknown:
        reasons.append(f"неизвестные права (блокируют публикацию): {unknown}")
    if restricted:
        reasons.append(f"лицензионные ограничения (нужно решение человека): {restricted}")
    return {
        "allowed": not unknown and not restricted,
        "unknown": unknown,
        "restricted": restricted,
        "attribution": attribution,
        "reasons": reasons,
    }
