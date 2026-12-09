# docs/PROGRESS.md — прогресс реализации GOAL_FULL.md

Формат записи (одна запись на сеанс/трек, добавлять в начало):

```
## <дата> — <трек> (коммит <короткий хеш>)

### Сделано
- ...

### Далее
- ...

### Заблокировано
- ... (или «нет»)
```

---

## 2026-12-09 — track/E: возобновляемость (коммит 048318a)

### Сделано
- GOAL_FULL.md создан (полный текст с Git-правилами G1–G7, P0/P1/P2).
- .gitignore дополнен: .kaggle/, kaggle.json, .kaggle-work/, logs/, *.wav, *.mp3 (ч runtime-артефакты и секреты не попадают в коммиты).
- Создана ветка track/E, коммит запушен в origin.

### Далее
- scripts/resume_check.sh (git status, git log -1, непушнутые коммиты, незавершённое из PROGRESS.md).
- Раздел в docs/FACTORY.md: как продолжить в новом аккаунте.
- track/F: scripts/factory_doctor.py + make factory-doctor.

### Заблокировано
нет
