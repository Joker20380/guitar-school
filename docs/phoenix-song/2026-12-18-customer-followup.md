# Phoenix Song — декабрьский кандидат, 2026-12-18

Это **не публикация и не акт приёмки**. Основа: `modernization/phoenix-song-20261119`
на SHA `76c1d10a489420c8bc7f62eda7b3c15e35c038b2`; отдельный checkout
`/tmp/phoenix-song-dec-18`, ветка `fix/phoenix-song-december-20261218`.
Локальный исходный checkout владельца был чистым. Production не изменялся;
его фактический deployment marker в этом этапе не считывался.

| Требование | Файлы | Статус | Доказательство / ограничение |
| --- | --- | --- | --- |
| Hero, направления, русский текст, community, отзывы | `templates/home.html`, `pages/content.py`, `templates/reviews.html`, `static/css/theme.css` | NOT_RUN | Исходные редакторские тесты прошли до последующих изменений; новый CSS/финальная версия не проверялись визуально по просьбе владельца. |
| EN Music blog, шесть пунктов меню, footer, локальный размер статьи | `templates/header.html`, `templates/footer.html`, `templates/journal/`, `static/journal/css/journal.css` | NOT_RUN | Ссылки тюнера сохранены в footer и на главной; локальный размер статьи 30–52px, точный жалобный элемент неизвестен. |
| Новая редакция ограниченных A3/A6/A8/A9 | `docs/phoenix-song/author-copy-v2.json`, `pages/test_author_copy.py`, `pages/test_workflows.py` | NOT_RUN | Исходное авторское ТЗ не менялось. RU: подпись направления, Китай, footer; EN: China и Music blog. Новая подпись направления — редакционное предложение на утверждение. |
| Публичные карточки, 0/1/много, права, приватный курс | `courses/catalog.py`, `courses/access.py`, `courses/views.py`, `templates/courses/`, `templates/home.html` | NOT_RUN | Тот же серверный компонент для главной/каталога; активный+рекламируемый, сортировка `(sort_order,title,pk)`, доступ по существующему enrollment, без N+1. Скрытый GET для остальных 404, POST 404. Детали уроков и свободное поле description убраны из публичной страницы во избежание утечки произвольных ссылок. Проверки после изменений не запускались. |
| Подтверждённый формат обучения | `templates/home.html` | NOT_RUN | Показаны только «Онлайн-встречи» / Live online lessons; второе имя не публиковалось, enum и цены не менялись. |
| Дедлайн и админская проверка домашки | `courses/models.py`, `courses/migrations/0010_lessonprogress_homework_review.py`, `courses/admin.py`, `courses/homework.py`, `courses/views.py`, `templates/[ru/]courses/student_course.html` | NOT_RUN | Additive nullable дата, отдельный флаг/аудит, статус в кабинете за 24 часа и после дедлайна. Это не email/push и не «сдано». Миграция, админский POST, разрешения и границы не проверены после запроса остановить тесты. |
| Утверждённые изображения и iOS/OG | `static/images/branding/phoenix-approved-*`, `phoenix-icon-*`, `phoenix-og-*`, `templates/base.html`, `templates/header.html`, `pages/views.py`, `docs/logo-assets.md` | NOT_RUN | Архив совпал по SHA256, WebP содержат альфу. OG 1200×630 просмотрен до просьбы остановить тестирование; Safari/iPhone не проверялся. Footer прежний. |
| PDF, браузеры, реальный микрофон | `courses/downloads.py`, `scripts/check_material_previews.py` (не изменялись) | NOT_RUN | Проверки новой версии не запускались; прежние отчёты 30.11 не подменяют проверку этого кандидата. |

До просьбы владельца «давай без тестирования» запускались изолированные
`config.test_settings` наборы: сначала 17/17 PASS для `pages.test_author_copy`,
`pages.test_home_refresh`, `pages.test_workflows`; затем 26 тестов из набора
`pages.test_author_copy`, `pages.test_home_refresh`, `courses.test_access_security`,
`courses.test_modernization`, `courses.tests`: 25 PASS, 1 SKIP. Они выполнены
**после** каталога, но до логотипов/миграции и не являются квалификацией итогового diff.
После просьбы владельца не выполнялись Django check, миграционные, полная
suite, Node, Chromium/WebKit, PDF, PostgreSQL, визуальные проверки и iPhone.
Снимков before/after итогового diff нет. Не заявлять candidate PASS.

## Открытые решения

- Уточнить точный текст второго формата («Онлайн видео + онлай...»), не назначать цены/условия за владельца.
- Подтвердить назначение пункта «Обучение»: временно ведёт к `/#directions`.
- Уточнить, какой именно «огромный шрифт» на исходном скриншоте; локальная правка касается только `.journal-article h1`.
- Утвердить окончательный footer logo; прежний wordmark оставлен.
- Подтвердить канал/расписание фоновых напоминаний; MVP сейчас только видимый в кабинете статус без доставки и без спама.
- 35-секундный аудиофайл о курсах не передан; содержимое голоса не известно и не прослушано.

## Публикационный gate (только после отдельного разрешения)

Не выкладывать этот непроверенный checkpoint. Для кандидата: Django check,
`makemigrations --check --dry-run`, полная suite на SQLite, PostgreSQL
миграционная репетиция с fingerprint существующих записей, права и admin POST,
Chromium EN/RU 320/390/768/1024/1280/1440, PDF/замки, отсутствие overflow,
скриншоты до/после и визуальный разбор, затем физический iPhone/микрофон
как отдельные проверки. Настоящие клиентские данные не использовать.
При отдельном согласовании публикации — сверить `.phoenix-deployment.json`,
source hashes/image/schema/свободное место на `/opt/apps/guitar-school`,
закрытый scoped backup source/static/marker и DB dump с checksum;
проверить data fingerprint до/после, мигрировать и collectstatic, перезапустить
только school web и проверить HTTPS EN/RU. Rollback — восстановить только
source/static/marker из backup с сохранением новой активности БД; миграцию
поля не удалять автоматически и старую БД поверх новых заявок не накатывать.

## Квалификация после разрешения владельца на проверки и публикацию

Владелец отдельно разрешил публикацию, затем разрешил необходимые проверки.
Исходный непроверенный checkpoint выше оставлен как история, но не как текущий
статус. На итоговом коде после исправления проверки favicon: SQLite 102/102
(2 пропуска PostgreSQL-only), PostgreSQL 102/102; `manage.py check` и
`makemigrations --check --dry-run` — PASS, `node scripts/test_tuner.cjs` — PASS.
На отдельной PostgreSQL 17 БД миграция 0009→0010 сохранила имеющиеся
`is_completed`, `completed_at` и `student_note`; новые поля имеют пустое/
ложное значение. Дополнительные тесты закрывают публичные и скрытые курсы,
текущий/истёкший доступ, дедлайн и проверку домашки, прямой POST администратора
и отказ сотруднику без разрешения. Потоковое закрытие FileResponse перевело
медиа-тесты на `TransactionTestCase`: до этого закрывалось тестовое соединение
в рамках общей транзакции PostgreSQL, а не production-код.

Изолированный Chromium проверил EN/RU 320/390/768/1024/1280/1440
при пустом каталоге и с тремя синтетическими курсами/статьями; без переполнения,
ошибок JS и с действующими якорями. PDF и другие учебные материалы проверены
EN/RU 320/390/768/1440: новая вкладка, побайтовая загрузка, замки,
отображение и отсутствие overflow. Артефакты только локально:
`/tmp/phoenix-dec-home-evidence`, `/tmp/phoenix-dec-home-three`,
`/tmp/phoenix-dec-material-evidence`. Скриншоты RU 390/1440 просмотрены;
тестовые объекты не отправлялись на production. Настоящий микрофон и
физический iPhone остаются отдельной непроведённой проверкой.

Read-only preflight production: `.phoenix-deployment.json` указывает
`e408c99c515e1d5ae159fe57c9c6bf3da5b7aae8`; web image
`sha256:715982149db56bdc31c62e1bd7cc40f80102e410fae0f11706f1f4ba41520ec1`;
на сервере применяется `courses.0009`, существуют 1 курс, 15 записей
прогресса и 1 отзыв. Это только агрегаты, без копирования личных данных.
Перед публикацией обязательны закрытые backup/dump, checksum, fingerprint
этих реальных записей до/после и сверка файлов установленной версии.
