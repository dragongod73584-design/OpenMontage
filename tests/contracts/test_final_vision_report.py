"""Регрессия: у каждой фразы Sears-пилота есть дословный EN-перевод для CLIP.

CLIP ViT-B/32 обучен на английском, поэтому скоринг идёт по переводу,
но оригинальная фраза остаётся источником правды. Если фразу сценария
изменили, а перевод не обновили — тест падает.
"""

from __future__ import annotations

from scripts.final_vision_report import EN, _section_texts
from scripts.sears_documentary_sample import PHRASES


def test_every_phrase_has_english_rendering():
    missing = [p["text"] for p in PHRASES if p["text"] not in EN]
    assert not missing, f"нет EN-перевода для фраз: {missing}"


def test_english_rendering_is_not_the_russian_text():
    # Перевод не должен быть копией русского текста (иначе CLIP-скоринг бессмыслен).
    for phrase in PHRASES:
        assert EN[phrase["text"]] != phrase["text"]


def test_section_texts_parses_script_sections():
    script = {"sections": [{"id": "p01", "text": "Первая фраза."}, {"id": "p02", "text": "Вторая фраза."}]}
    texts = _section_texts(script)
    assert texts == {"p01": "Первая фраза.", "p02": "Вторая фраза."}
