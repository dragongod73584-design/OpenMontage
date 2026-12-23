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

## Официальный Custom Startup Script (настройка инстанса)

Официальный механизм найден в документации Alibaba Cloud PAI-DSW
(раздел «Create a DSW instance» → Console parameter reference, и API
`CreateInstance` / `GetUserCommand`):

* Консоль: PAI → Interactive Modeling (DSW) → Create Instance →
  **More configurations** → **Custom Startup Script**.
* API/CLI: `pai dsw instance create ... --startup-script "..."`
  (поля `StartupScript` / `OnStart` в `CreateInstanceRequest`).

Семантика (официальная):

* Скрипт выполняется при каждом старте инстанса — «each time the
  instance starts» (в API: `OnStart` / `StartupScript`).
* Он запускается после того, как образ и ресурсы готовы, но до
  запуска JupyterLab, Code Server и других dev-приложений.
* Таймаут 3 минуты; логи скрипта — в `/var/log/user-command/`.

Важно: настройка Custom Startup Script относится к самой инстансе.
Она переживает перезапуск контейнера внутри того же пода, но **не
переносится** при полном пересоздании инстанса (новый инстанса создаётся
из образа и теряет настройки инстанса). Поэтому для каждого нового
инстанса скрипт нужно задать заново (при создании через консоль или
через `--startup-script`).

Шаблон скрипта (idempotent, ставится в репозиторий):
`scripts/kilo-custom-startup.sh` — устанавливает `@kilocode/cli`
в постоянный prefix `/mnt/workspace/.npm-global`, если `kilo` ещё
не виден.

## Custom Image (образ с предустановленным CLI)

Параметр **Image** при создании инстанса поддерживает типы:

* **Alibaba Cloud Image** — официальные образы PAI;
* **Custom Image** — пользовательский образ, зарегистрированный в PAI
  (репозиторий должен быть доступен для публичного pull или храниться
  в Container Registry (ACR); регистрация: AI Asset Management →
  Images → Custom Image);
* **Image Address** — адрес публичного образа.

То есть можно построить образ на базе официального образа DSW и
встроить в него установку CLI (`npm install -g @kilocode/cli`),
зарегистрировать его как Custom Image, и при создании инстанса
выбрать его в параметре Image. Тогда CLI будет присутствовать в
каждом новом инстансе без ручной установки.

## Пересоздание инстанса против рестарта контейнера: что происходит с CLI

Разница принципиальная:

* **Рестарт контейнера внутри того же пода** — pod жив, `/etc/dsw`
  (volume `kubernetes.io~empty-dir/dsw-env`) жив, `/root` (overlay)
  сбрасывается только вместе с контейнером, но rc-файлы восстанавливаются
  prestart-хуком. CLI в `/mnt/workspace/.npm-global` доступен; bootstrap
  и hook восстанавливают `PATH`, `NPM_CONFIG_PREFIX` и rc wiring.
* **Пересоздание инстанса** (pod удаляется, инстанс создаётся заново
  из образа) — жив только `/mnt/workspace` (NFS). `/etc/dsw`,
  `/root`, `/etc` (кроме `/etc/dsw`), `/usr`, `/opt` — всё сброшено.

Что конкретно происходит с CLI в каждом случае:

| Событие | CLI в `/mnt/workspace/.npm-global` | node | PATH в новом терминале | rc wiring (`source /mnt/workspace/.bash_profile_custom`) |
| --- | --- | --- | --- | --- |
| Рестарт контейнера в том же pod | файлы на месте; bootstrap подключает prefix в `PATH` | доступен (volume `/etc/dsw` + `/root/.nvm` при живом pod) | содержит `/mnt/workspace/.npm-global/bin` | восстанавливается prestart-хуком (`/etc/dsw/bin/prestart/99_kilo_cli_persist.sh` + блоки в rc) |
| Пересоздание инстанса | файлы на месте (prefix живёт на NFS) | недоступен (node был в `/etc/dsw/runtime/export_bin` или `/root/.nvm`) | не содержит prefix bin (rc wiring потерян) | отсутствует (rc-файлы сброшены) |
| Пересоздание инстанса + .bash_profile_custom self-heal | при наличии node — CLI устанавливается/виден | как выше | self-heal добавляет prefix bin в `PATH` | .bash_profile_custom source'ится только если кто-то его source'ит |

Вывод: после полного пересоздания инстанса сам CLI (файлы в
`/mnt/workspace/.npm-global`) может остаться на месте, но без node он не
выполняется, а без rc wiring новый терминал его не видит. Поэтому
полное восстановление требует либо официального Custom Startup Script
(шаблон `scripts/kilo-custom-startup.sh`), либо Custom Image с
предустановленным CLI, либо ручной `source /mnt/workspace/.bash_profile_custom`.

## Что исправлено

1. CLI переустановлен в постоянный prefix:
   `/mnt/workspace/.npm-global` (`npm install -g --prefix ... @kilocode/cli@7.10.0`).
2. `/mnt/workspace/kilo-persistence.sh` — идемпотентный bootstrap:
   добавляет `/mnt/workspace/.npm-global/bin` в `PATH`, экспортирует
   `NPM_CONFIG_PREFIX` (тот же путь видит `npm config get prefix`), а если
   node не найден (нет `/root/.nvm`) — добавляет `/etc/dsw/runtime/export_bin`.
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
4. `/mnt/workspace/.bash_profile_custom` — точка входа для rc-файлов и
   `/etc/profile.d/kilo-persist.sh`: он источает канонический bootstrap
   `/mnt/workspace/kilo-persistence.sh` и содержит fallback самопроверки:
   при каждом новом терминале, который source'ит этот файл, быстро
   проверяется `command -v kilo`; если CLI не найден, выполняется
   `npm install -g --prefix /mnt/workspace/.npm-global @kilocode/cli`
   в правильный prefix без участия владельца.
5. Исходники механизма в репозитории (все на `/mnt/workspace`, то есть
   переживают пересоздание):
   * `scripts/setup-kilo-persistence.sh` — идемпотентная установка/починка;
   * `scripts/kilo-persistence-bootstrap.sh` — канонический bootstrap;
   * `scripts/kilo-prestart-hook.sh` — канонический prestart-хук;
   * `scripts/bash_profile_custom` — канонический контент
     `/mnt/workspace/.bash_profile_custom` (bootstrap + self-heal);
   * `scripts/kilo-custom-startup.sh` — контент официального
     Custom Startup Script (DSW console);
   * `scripts/test-kilo-persistence.sh` — тест.

## Как проверено

```
bash /mnt/workspace/projects/OpenMontage/scripts/test-kilo-persistence.sh
```

Тест моделирует «свежий контейнер»: чистит `/root/.bashrc`, `/root/.profile`,
`/etc/profile.d/kilo-persist.sh` и симлинки в `/etc/dsw/runtime/export_bin`,
запускает prestart-хук так же, как это делает `entrypoint-main`, затем открывает
новые non-login и login-терминалы без ручного `source` и проверяет:

```
PASS: CLI installed in persistent prefix /mnt/workspace/.npm-global
PASS: prestart hook applied
PASS: rc files and profile.d source /mnt/workspace/.bash_profile_custom
PASS: .bash_profile_custom contains kilo check + npm install self-heal
PASS: scripts/kilo-custom-startup.sh syntax OK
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

Автоматический fallback (самопроверка в `.bash_profile_custom`): при
источении этого файла (rc-файлы, `/etc/profile.d/kilo-persist.sh`,
официальный Custom Startup Script по шаблону `scripts/kilo-custom-startup.sh`)
проверяется `command -v kilo`; если CLI не найден, выполняется
`npm install -g --prefix /mnt/workspace/.npm-global @kilocode/cli`
без участия владельца.

Восстановление полных автопухов (необязательно, если нужно вернуть автоматический
режим после потери `/etc/dsw`):

```bash
bash /mnt/workspace/projects/OpenMontage/scripts/setup-kilo-persistence.sh
```

Скрипт идемпотентен: переустанавливает CLI в `/mnt/workspace/.npm-global`,
переустанавливает bootstrap/hook и переподключает rc-файлы.

## Секреты

В скриптах и документации нет секретов; токены и креды не пишутся.
