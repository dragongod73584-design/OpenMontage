# Команда: /factory-status

Назначение: краткий отчёт по очереди тем (`queue/topics.yaml`) и проектам (`projects/`).
Не изменяет состояние, только читает и выводит сводку.

## Шаги выполнения

1. **Прочитать очередь.** Загрузить `queue/topics.yaml`.
   Подсчитать темы по статусам: `pending`, `in_progress`, `completed`, `blocked`.

2. **Пройтись по проектам.** Для каждой директории в `projects/` (кроме `demos/`):
   - определить project_id (имя директории);
   - найти последний чекпоинт (`checkpoint_*.json`) и его этап/статус;
   - проверить наличие `renders/final.mp4`;
   - проверить наличие `artifacts/asset_manifest.json` (или эквивалента).

3. **Вывести отчёт** в формате:

```
FACTORY STATUS
==============

Очередь (queue/topics.yaml):
  pending:      N
  in_progress:  N
  completed:    N
  blocked:      N

Проекты (projects/):
  <project_id>   этап=<stage>   статус=<checkpoint status>   final.mp4=<есть/нет>   manifest=<есть/нет>
  ...

Следующая тема к взятию: <id первой pending темы> или "нет тем со статусом pending".

Блокировки: см. BLOCKERS.md (если файл есть).
```

## Правила
- Только чтение. Не вызывать платные API, не тратить деньги.
- Секреты не печатать.
- Если `queue/topics.yaml` отсутствует — вывести сообщение и завершиться с кодом 0.
