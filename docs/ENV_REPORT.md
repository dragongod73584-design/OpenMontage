# docs/ENV_REPORT.md

# Окружение и разведка — отчет (трек A)

## Версии
| Компонент | Версия | Требование GOAL.md | Статус |
|-----------|--------|--------------------|--------|
| Python | 3.14.2 | — | OK |
| Node.js | v24.22.2 | 22.23.4+ | OK |
| FFmpeg | 4.4 (/opt/conda/bin/ffmpeg) | — | OK |
| FFprobe | 4.4 (/opt/conda/bin/ffprobe) | — | OK |
| npx | 11.19.1 | — | OK |
| venv | .venv (активен) | — | OK |

## make setup
Выполнен ранее — виртуальное окружение `.venv` создано, зависимости из `requirements.txt` установлены, Remotion composer (`remotion-composer/node_modules`) собран, `.env` создан из `.env.example`.

## make test-contracts
**Результат: 1515 passed, 9 skipped** (базовая ветка, до новых тестов трека B/C/D).

## make demo
Запущен в фоне (`make demo` → `render_demo.py`,ゼро-ключ демон на Remotion-компонентах). Процесс стартовал, рендеринг видеороликов ещё идёт. Финальный статус будет сверен отдельно (см. блокировку/примечание ниже).

## npx --yes hyperframes doctor (make hyperframes-doctor)
**Статус: OK.** Runtime доступен.
- Node.js v24.22.2 (linux x64), FFmpeg 4.4, npx доступен
- hyperframes CLI 0.10.23 (latest), npm пакет разрешен
- `runtime_available: true`, `cli_probe_status: ok`
- Предупреждения (не блокируют): /dev/shm 64 MB (Chrome хочет ≥256 MB), whisper-cpp не найден, TTS Kokoro не установлен, BGM MusicGen не установлен — все опциональны.
- Есть замечание к правам на `/home/codespace/.cache` (групповая запись) — HyperFrames может отказать в кэше; при необходимости выставить `HYPERFRAMES_CACHE_DIR`.

## Preflight — registry.provider_menu_summary()
Собран и приведен ниже в сокращенном виде (полный JSON сохранен в контексте сессии).

### Композиционные рантаймы
- ffmpeg: true
- remotion: true
- hyperframes: true

### Возможности (configured / total)
- 3d_asset_acquisition: 1/1
- 3d_asset_generation: 0/2 (atlas_cloud, fal — не настроены)
- 3d_world_generation: 1/1
- 3d_world_rendering: 0/1 (blender)
- analysis: 7/14
- audio_processing: 2/2
- avatar: 0/5
- character_animation: 6/6
- clip_acquisition: 1/1
- enhancement: 2/7
- graphics: 1/3 (manim, mermaid — не настроены)
- image_generation: 0/31 (все провайдеры require API ключ, не настроены)
- music_generation: 0/8
- music_library: 0/1
- music_search: 1/2 (pixabay_music OK, freesound нет ключа)
- publish: 1/1 (local)
- screen_capture: 2/2
- sound_effects: 0/1
- source_ingest: 0/1 (yt-dlp)
- subtitle: 2/2
- tts: 0/19 (все require API ключ)
- video_generation: 0/35 (все require API ключ, не настроены)
- video_post: 9/10 (bmts-lite не настроен)

### Вывод
В Codespace доступны только локальные/бесплатные возможности: FFmpeg/ffprobe, Remotion, HyperFrames,キャラクター анимация, субтитры, поиск музыки Pixabay. Всё GPU/облачное generatio (изображения, видео, TTS, музыка) — не настроено (нет ключей API), что соответствует задаче: тяжелая генерация уходит на Kaggle, остальное — в Codespace. Платные API не вызывались, денег не трачено.

## Блокировки / примечания
- `make demo` запущен в фоне, финальный статус не подтвержден командой на момент написания отчета — требует повторной проверки.
- Kaggle ключи (KAGGLE_USERNAME / KAGGLE_KEY) не настроены — трек B будет работать только в mock-режиме.

## Следующие шаги (трек A)
Дождаться завершения `make demo`, зафиксировать результат. Перейти к треку B (мост на Kaggle) в отдельной ветке.
