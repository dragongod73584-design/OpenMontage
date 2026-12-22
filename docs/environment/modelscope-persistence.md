# ModelScope persistence: Kilo Code CLI

## Кратко: настоящая причина

Kilo Code CLI (`@kilocode/cli`) и npm-global prefix стояли в `/root/.nvm/...`.
`/root` и `/etc` (кроме volume `/etc/dsw`) лежат в слое контейнера (overlay)
и сбрасываются при пересоздании контейнера/инстанса. Новый терминал не видел
`/mnt/workspace/.npm-global/bin`, потому что `PATH` его не содержал.

Bootstrap для `PATH` жил в `/root/.bashrc` (тоже overlay) и подключал
`/mnt/workspace/.bash_profile_custom`. При проверке оказалось, что строки
`source /mnt/workspace/.bash_profile_custom` в актуальном `/root/.bashrc`
не было (пустой `grep`), а сам `~/.bashrc` исчезает при пересоздании.
То есть автоподключение не работало и после пересоздания не могло работать.
После настройки блок с этой строкой присутствует в `/root/.bashrc` и
`/root/.profile`; он восстанавливается скриптом prestart-хука при каждом
контейнерном старте (см. раздел «Что исправлено»).

Дополнительная причина: `kilo` — это Node-скрипт (`#!/usr/bin/env node`).
В `/usr/bin/node` нет; node есть только в `/root/.nvm` (эфемерный) и в
`/etc/dsw/runtime` (volume). Поэтому смена одного лишь `PATH` недостаточна —
нужен также доступ к node.

## Что переживает пересоздание

Проверено через `findmnt` и исследование поведения ModelScope DSW:

| Путь | Где лежит | Переживает пересоздание контейнера в том же pod | Переживает пересоздание pod/инстанса |
| --- | --- | --- | --- |
| `/mnt/workspace` | NFS (persistent volume) | да | да |
| `/root/.nvm`, `/root/.bashrc`, `/root/.profile` | overlay | нет | нет |
| `/etc` (кроме `/etc/dsw`) | overlay | нет | нет |
| `/etc/dsw` | volume (`kubernetes.io~empty-dir/dsw-env`) | да | нет (emptyDir живёт с pod) |
| `/usr`, `/opt` | overlay | нет | нет |

Выводы:

* Пока жив **pod** (перезапуск контейнера внутри того же pod), `/etc/dsw`
  переживает, и prestart-хук ниже автоматически восстанавливает всё.
* При **пересоздании pod/инстанса из образа** `/etc/dsw` и `/root` сбрасываются,
  остаётся только `/mnt/workspace`. Автоматического user-level хука, который
  ModelScope запускает из `/mnt/workspace` при старте, не существует
  (проверено по исходникам DSW: `entrypoint-main` исполняет только
  `/etc/dsw/bin/prestart/*_*`, а не файлы из workspace). В этом случае
  работает ручной fallback из раздела ниже; сам CLI остаётся в `/mnt/workspace`.

## Что исправлено

1. CLI переустановлен в постоянный prefix:
   `/mnt/workspace/.npm-global` (`npm install -g --prefix ... @kilocode/cli@7.10.0`).
2. `/mnt/workspace/kilo-persistence.sh` — идемпотентный bootstrap:
   добавляет `/mnt/workspace/.npm-global/bin` в `PATH`, экспортирует
   `NPM_CONFIG_PREFIX` (тот же путь видит `npm config get prefix`), а если
   `node` не найден (нет `/root/.nvm`) — добавляет `/etc/dsw/runtime/export_bin`.
3. `/etc/dsw/bin/prestart/99_kilo_cli_persist.sh` — prestart-хук.
   `entrypoint-main` при каждом старте контейнера выполняет все скрипты
   `/etc/dsw/bin/prestart/*_*`. Хук восстанавливает bootstrap,
   `/mnt/workspace/.bash_profile_custom` (shim, который источает
   `/mnt/workspace/kilo-persistence.sh`), дописывает в `/root/.bashrc` и
   `/root/.profile` блок с строкой `source /mnt/workspace/.bash_profile_custom`,
   создаёт `/etc/profile.d/kilo-persist.sh` (login-шеллы, источует
   `/mnt/workspace/.bash_profile_custom`) и симлинки
   `/etc/dsw/runtime/export_bin/{kilo,kilocode}` (шеллы, которые не читают rc).
   Благодаря этому новые терминалы получают правильный `PATH` без ручного
   `source`.
4. Исходники механизма в репозитории (все на `/mnt/workspace`, то есть
   переживают пересоздание):
   * `scripts/setup-kilo-persistence.sh` — идемпотентная установка/починка;
   * `scripts/kilo-persistence-bootstrap.sh` — канонический bootstrap;
   * `scripts/kilo-prestart-hook.sh` — канонический prestart-хук;
   * `scripts/test-kilo-persistence.sh` — тест.

`/mnt/workspace/.bash_profile_custom` — точка входа для rc-файлов и
`/etc/profile.d/kilo-persist.sh`: он источает канонический bootstrap
`/mnt/workspace/kilo-persistence.sh`.

## Как проверено

```
bash /mnt/workspace/projects/OpenMontage/scripts/test-kilo-persistence.sh
```

Тест моделирует «свежий контейнер»: чистит `/root/.bashrc`, `/root/.profile`,
`/etc/profile.d/kilo-persist.sh` и симлинки в `/etc/dsw/runtime/export_bin`,
запускает prestart-хук так же, как это делает `entrypoint-main`, затем открывает
новые non-login и login-шеллы без ручного `source` и проверяет:

```
PASS: CLI installed in persistent prefix /mnt/workspace/.npm-global
PASS: prestart hook applied
PASS: new interactive terminal (non-login) resolves kilo without manual source
PASS: new login terminal resolves kilo without manual source
PASS: npm prefix in new shell is /mnt/workspace/.npm-global
PASS: manual one-step fallback works after full recreation
```

Реальное «закрыть/открыть терминал» эквивалентно новому интерактивному шеллу:
`bash -ic` (non-login, читает `~/.bashrc`) и `bash -lc` (login, читает
`/etc/profile` + `~/.profile`). Тест использует именно эти пути.

В текущей оболочке после setup:

```
$ bash -ic 'command -v kilo && kilo --version' 2>/dev/null
/mnt/workspace/.npm-global/bin/kilo
7.10.0
$ bash -lc 'command -v kilo && kilo --version' 2>/dev/null
/mnt/workspace/.npm-global/bin/kilo
7.10.0
$ bash -lc 'npm config get prefix' 2>/dev/null | grep /mnt/workspace
/mnt/workspace/.npm-global
```

## Ручной fallback (если /etc/dsw и /root сброшены при пересоздании инстанса)

Одна-две команды, выполняются в новом терминале (работает, пока node ещё
доступен, например из `/etc/dsw/runtime/export_bin` внутри того же pod):

```bash
export PATH=/mnt/workspace/.npm-global/bin:/etc/dsw/runtime/export_bin:$PATH
kilo --version
```

Первая строка добавляет и CLI, и node (DSW-сборку); вторая — проверка.
Для `kilocode` используется тот же prefix.

Ограничение: node сами по себе не живут в `/mnt/workspace` — после полного
пересоздания инстанса (pod тоже удалён) node нужно будет переустановить
вручную; сам CLI при этом остаётся в `/mnt/workspace/.npm-global`.

Восстановление полных автопухов (необязательно, если нужно вернуть автоматический
режим после потери `/etc/dsw`):

```bash
bash /mnt/workspace/projects/OpenMontage/scripts/setup-kilo-persistence.sh
```

Скрипт идемпотентен: переустанавливает CLI в `/mnt/workspace/.npm-global`,
переустанавливает bootstrap/hook и переподключает rc-файлы.

## Секреты

В скриптах и документации нет секретов; токены и креды не пишутся.