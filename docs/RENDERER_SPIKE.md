# RENDERER_SPIKE.md — спайк Motion Canvas и ECharts (не интеграция)

Ветка: `track/renderer-spike` (эксперимент, **в main не сливается**). Основной рендер не менялся:
Remotion остаётся как есть (лицензия Remotion не пересматривалась; обязательной платы нет).

Окружение: Codespace, Node v24.22.2, npm, без GPU. Дата: 2026-12-09.

## ECharts (npm `echarts` 6.1.0)

**Установка:** 2.7 с (3 пакета, `npm install echarts`).

**Тестовая сцена:** линейный график 1280×720 (SSR, SVG-рендерер, без браузера):

```js
const chart = echarts.init(null, null, { renderer: 'svg', ssr: true, width: 1280, height: 720 });
chart.setOption({ /* line chart */ });
const svg = chart.renderToSVGString();
```

**Замер:**

```
svg_bytes= 4801 render_ms= 62.6
```

- 62.6 мс на кадр 1280×720 → 3-секундный клип 30 fps (90 кадров) ≈ **5.6 с** машинного времени.
- Работает в чистом Node, без браузера, без canvas-зависимостей.
- Интеграционные трудозатраты: **низкие** (один node-скрипт; SVG вставляется в Remotion как изображение или в HyperFrames как inline SVG).

## Motion Canvas (@motion-canvas/core + 2d 3.17.2)

**Установка:** 13.3 с (31 пакет).

**Попытки рендера:**

1. Импорт в чистом Node:
   ```
   core import FAIL: Directory import '.../@motion-canvas/core/lib/meta' is not supported resolving ES modules
   2d import FAIL: Directory import '.../@motion-canvas/2d/lib/code' is not supported resolving ES modules
   ```
   Пакеты рассчитаны на бандлер, а не на Node-резолвинг.
2. Vite + puppeteer (Chrome):
   - доп. установка vite + @motion-canvas/vite-plugin + puppeteer: **45 с** (ещё ~100+ пакетов);
   - установка Chrome для puppeteer: 2.4 с (уже в кэше хоста);
   - Vite-страница поднялась за 324 мс, но прямое создание `View2D` упало:
     ```
     Error: The scene is not available in the current context.
       at useScene → useScene2D → new Node → new View2D
     ```
   - Узлы Motion Canvas требуют контекста сцены, который создаётся только полным проектом
     (`src/project.ts` + плеер), т.е. нужен весь официальный пайплайн Vite-плагина + браузерного плеера
     и автоматизация его UI/экспортёра для получения кадров.
3. Дальше не шли (правило: не более 3 попыток). Полноценный рендер через плеер требует
   `@motion-canvas/ui` + ffmpeg-экспортёра и автоматизации UI — оценочно **1–2 дня** работы,
   с хрупкой браузерной зависимостью.

## Вывод: стоит ли интегрировать

| Критерий | ECharts | Motion Canvas |
|----------|---------|---------------|
| Установка | 2.7 с, 3 пакета | 13.3 с + 45 с (vite/puppeteer) |
| Headless-рендер | ✅ 62.6 мс/кадр (SSR SVG) | ❌ без браузерного плеера не рендерится |
| Внешние зависимости | нет | Vite, Chrome/puppeteer, UI-плеер |
| Трудозатраты интеграции | низкие | высокие (1–2 дня, хрупко) |
| Что даёт | статические и анимационные графики из данных | выразительная программная 2D-анимация |
| Рекомендация | **интегрировать при необходимости графиков** | **не интегрировать сейчас** |

**Итог:** для диаграмм и data-driven сцен использовать ECharts (быстро, детерминированно,
без браузера). Motion Canvas не интегрировать: измеренная стоимость и хрупкость не оправданы,
пока не появится явная задача на его уникальные возможности (сложная программная анимация).
Обе библиотеки не заменяют Remotion как основной рендер.
