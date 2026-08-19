# Сарахси Эдвайзори — корпоративный сайт

Сайт ОсОО «Сарахси Эдвайзори» / LLC "Sarakhsi Islamic Finance and Legal Advisory" — юридические услуги в сфере исламских финансов.

**Стек:** Nuxt 3 (Vue 3, SSR) · FastAPI · PostgreSQL · Docker
**Языки:** RU (по умолчанию) · EN (`/en`) · AR (`/ar`, RTL) · KY (`/ky`)

Дизайн собран по макету `sarakhsi-site.html`. **Весь контент страницы приходит из
базы** — в компонентах нет ни одной зашитой строки. Как править — см. [ADMIN.md](ADMIN.md).

## Быстрый старт (dev)

```bash
cp .env.example .env       # при необходимости поменять пароли/токен
docker compose up --build
```

Сид запускается сам при старте контейнера бекенда, отдельная команда не нужна.
Вручную — если надо перезалить:

```bash
docker compose exec backend python -m app.seed          # добавить недостающие записи
docker compose exec backend python -m app.seed --fill   # + дозаполнить пустые поля
docker compose exec backend python -m app.seed --force  # вернуть тексты макета
```

`--fill` подхватывает новые переводы из `backend/app/translations/*.json`, но не
трогает непустые значения, поэтому правки из админки переживают деплой. Именно
он выполняется при старте контейнера.

- Сайт: http://localhost:3000
- Админка: http://localhost:3000/admin (вход по `ADMIN_TOKEN` из `.env`)
- API: http://localhost:8000/api/health, Swagger: http://localhost:8000/docs

Боевой сервер (Ubuntu) поднимается одной командой — `sudo ./deploy.sh`:
сайт, HTTPS и почтовый сервер. Подробности в [DEPLOY.md](DEPLOY.md).
- Админ-CRUD: через `/docs`, заголовок `X-Admin-Token` (значение `ADMIN_TOKEN` из `.env`)

## Прод

```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml up --build -d
```

Сайт на порту 80 (nginx → Nuxt SSR + `/api` → FastAPI). Миграции и сид
выполняются автоматически при старте бекенда.

## Структура

```
backend/
  app/
    models.py        site_settings, content_items, services, articles, testimonials,
                     книги, подкасты, заявки
    media.py         хранилище файлов: книги, аудио, обложки (том `media`)
    schemas.py       pydantic-схемы публичного API и админки
    deps.py          выбор языка, fallback на ru, проверка админ-токена
    serializers.py   ORM -> публичные схемы с разрешённым языком
    routers/
      site.py        GET /api/site — весь контент главной одним запросом (для SSR)
      admin.py       CRUD всего контента, X-Admin-Token
      services.py articles.py testimonials.py contact.py
      books.py podcasts.py  библиотека и выпуски подкастов
    seed.py          идемпотентный сидер (режимы skip / --fill / --force)
    seed_data.py     русские тексты макета: настройки, блоки, услуги, статьи, отзывы
    seed_schemes.py  SVG-схемы договоров, подписи на четырёх языках
    i18n_overlay.py  наложение переводов из translations/ на тексты сидера
    translations/    en.json, ar.json, ky.json — переводы по ключу «запись:поле»
  alembic/versions/  0001 — базовые таблицы, 0002 — редактируемый контент,
                     0006 — книги и подкасты
frontend/
  pages/admin.vue          админка: правка всего контента, вход по ADMIN_TOKEN
  components/admin/        редактор коллекций, языковые вкладки, список строк
  composables/useAdmin.ts  клиент /api/admin и описание редактируемых сущностей
  composables/useSite.ts   один SSR-запрос /api/site + хелперы t() / list()
  components/              секции страницы, каждая рисует данные из БД
  pages/                   index (одностраничник), blog, library, podcasts
  assets/styles/           tokens.css и site.css — дизайн из макета
nginx/                     прод-конфиг
ADMIN.md                   как править контент
plan.md                    план реализации
```

## API

| Метод | Путь | Назначение |
|---|---|---|
| GET | `/api/health` | проверка живости и БД |
| GET | `/api/site?lang=` | весь контент главной одним запросом |
| GET | `/api/settings?lang=` | плоская карта строк сайта |
| GET | `/api/content?section=&lang=` | списочные блоки |
| GET | `/api/services?lang=` | услуги |
| GET | `/api/articles?lang=&page=`, `/api/articles/{slug}` | блог |
| GET | `/api/books?lang=`, `/api/books/{slug}` | библиотека |
| GET | `/api/podcasts?lang=`, `/api/podcasts/{slug}` | выпуски подкастов |
| GET | `/api/testimonials?lang=` | отзывы |
| POST | `/api/contact` | заявка с формы |
| * | `/api/admin/*` | редактирование, заголовок `X-Admin-Token` |
| POST | `/api/admin/media?kind=book\|podcast\|cover` | загрузка файла в хранилище |
| GET | `/media/...` | файлы книг и аудио (на проде отдаёт nginx) |
