"""Source provenance for business-documentary assets.

Каждый скачанный файл (видео, фото, документ) обязан нести:
  - url           исходный URL (не прямой CDN, а страница источника)
  - creator       автор/издатель
  - license       лицензия (строка или URL)
  - commercial_restrictions  коммерческие ограничения (строка; "none" если нет)
  - accessed_at   дата доступа (ISO)

Отсутствие любого поля = ошибка QA. Никакой тихой подмены.
"""

from __future__ import annotations

from datetime import date
from typing import Any

REQUIRED_PROVENANCE_FIELDS = (
    "url",
    "creator",
    "license",
    "commercial_restrictions",
    "accessed_at",
)

# Значения-заглушки, которые не считаются заполненными.
_PLACEHOLDERS = {"", "n/a", "na", "none", "unknown", "tbd", "todo", "?", "-", "null"}

# Известные ограничения, которые стоит помечать явно (предупреждение, не ошибка).
RESTRICTIVE_MARKERS = ("non-commercial", "noncommercial", "no derivatives", "nd", "nc", "editorial only", "no commercial")


def _is_filled(value: Any) -> bool:
    if value is None:
        return False
    text = str(value).strip().lower()
    return bool(text) and text not in _PLACEHOLDERS


def validate_provenance(provenance: dict[str, Any] | None) -> list[str]:
    """Возвращает список проблем (пусто = всё в порядке)."""
    problems: list[str] = []
    if not isinstance(provenance, dict):
        return [f"provenance отсутствует (нужны поля: {', '.join(REQUIRED_PROVENANCE_FIELDS)})"]
    for field in REQUIRED_PROVENANCE_FIELDS:
        value = provenance.get(field)
        if field == "commercial_restrictions":
            if value is None or str(value).strip() == "":
                problems.append("commercial_restrictions не указано (используйте 'none' если ограничений нет)")
            continue
        if not _is_filled(value):
            problems.append(f"{field} не указан")
    url = str(provenance.get("url") or "")
    if url and not url.startswith(("http://", "https://", "local://")):
        problems.append(f"url должен быть http(s) или local://: {url!r}")
    accessed = str(provenance.get("accessed_at") or "")
    if accessed and not _looks_like_date(accessed):
        problems.append(f"accessed_at должен быть датой (ISO): {accessed!r}")
    return problems


def _looks_like_date(value: str) -> bool:
    try:
        date.fromisoformat(value[:10])
        return True
    except ValueError:
        return False


def commercial_warning(provenance: dict[str, Any]) -> str | None:
    """Предупреждение, если у источника некоммерческие ограничения."""
    text = f"{provenance.get('license', '')} {provenance.get('commercial_restrictions', '')}".lower()
    if any(marker in text for marker in RESTRICTIVE_MARKERS):
        return (
            "источник может быть ограничен для коммерческого использования "
            f"(license={provenance.get('license')!r}, "
            f"commercial_restrictions={provenance.get('commercial_restrictions')!r})"
        )
    return None


def make_provenance(
    *,
    url: str,
    creator: str,
    license: str,
    commercial_restrictions: str = "none",
    accessed_at: str | None = None,
) -> dict[str, str]:
    """Собирает provenance-словарь (accessed_at по умолчанию — сегодня)."""
    return {
        "url": url,
        "creator": creator,
        "license": license,
        "commercial_restrictions": commercial_restrictions,
        "accessed_at": accessed_at or date.today().isoformat(),
    }


def attach_provenance(asset: dict[str, Any], provenance: dict[str, Any]) -> dict[str, Any]:
    """Возвращает копию ассета с вложенным provenance (и плоскими полями)."""
    problems = validate_provenance(provenance)
    if problems:
        raise ValueError("; ".join(problems))
    merged = dict(asset)
    merged["provenance"] = dict(provenance)
    # Плоские поля для совместимости с asset_manifest схемой.
    merged.setdefault("original_url", provenance.get("url"))
    merged.setdefault("creator", provenance.get("creator"))
    merged.setdefault("license", provenance.get("license"))
    merged["commercial_restrictions"] = provenance.get("commercial_restrictions")
    merged["accessed_at"] = provenance.get("accessed_at")
    warning = commercial_warning(provenance)
    if warning:
        merged["license_warning"] = warning
    return merged
