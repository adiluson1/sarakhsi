# План реализации: сайт «Сарахси Эдвайзори»

**Стек:** Nuxt 3 (Vue 3, SSR) + FastAPI (Python) + PostgreSQL + Docker
**Языки:** RU + EN + AR (арабский — RTL)

## Контекст

Корпоративный сайт ОсОО «Сарахси Эдвайзори» / LLC "Sarakhsi Islamic Finance and Legal Advisory" — юридические услуги в сфере исламских финансов (Кыргызстан, домен sarakhsi.org). По ТЗ («ТЗ сарахси.docx»): 5 разделов — Главная, Услуги, О компании, Блог, Контакты; стиль — зелёный/золотой/белый, исламские геометрические паттерны, акцент на доверие и шариатское соответствие. Весь стек поднимается одной командой `docker compose up`.

**SSR обязателен** (SEO для юруслуг и блога) → фронт на **Nuxt 3**: Vue 3 с серверным рендерингом из коробки, файловый роутинг, `@nuxtjs/i18n` с локализованными URL (`/`, `/en/...`, `/ar/...`) и hreflang — поисковики индексируют готовый HTML на всех трёх языках.

## Структура репозитория

```
daniyar/
├── docker-compose.yml            # dev: db + backend + frontend (nuxt dev)
├── docker-compose.prod.yml       # prod: nginx → nuxt node-server + backend
├── .env.example                  # DB creds, ADMIN_TOKEN, CORS, API_BASE
├── backend/
│   ├── Dockerfile
│   ├── pyproject.toml            # fastapi, uvicorn, sqlalchemy>=2, alembic, pydantic-settings, psycopg
│   ├── alembic/
│   └── app/
│       ├── main.py               # app, CORS, /api/health
│       ├── config.py  db.py  models.py  schemas.py  deps.py  seed.py
│       └── routers/              # articles, services, testimonials, contact, admin
├── frontend/                     # Nuxt 3
│   ├── Dockerfile                # dev: nuxt dev; prod: multi-stage build → node .output/server
│   ├── nuxt.config.ts            # modules: @nuxtjs/i18n; runtimeConfig: apiBase (server/client)
│   ├── i18n/locales/             # ru.json, en.json, ar.json
│   ├── app.vue  layouts/default.vue   # header/footer, <html lang/dir> через useHead/i18n
│   ├── pages/                    # index, services, about, blog/index, blog/[slug], contacts
│   ├── components/               # AppHeader, AppFooter, LanguageSwitcher, ServiceCard,
│   │                             # TestimonialCard, ContactForm, WhatsAppButton
│   ├── composables/useApi.ts     # обёртка над useFetch с apiBase и текущей локалью
│   └── assets/styles/            # tokens.css (зелёный/золотой/белый), паттерны SVG
└── nginx/nginx.conf              # prod: / → nuxt:3000, /api → backend:8000, gzip
```

## Ключевые решения

- **SSR (Nuxt 3):** все страницы рендерятся на сервере; данные тянутся через `useFetch`/`useAsyncData` (SSR-aware, без дублирования запросов на клиенте). `runtimeConfig.apiBase`: на сервере — `http://backend:8000` (внутри docker-сети), на клиенте — `/api`. SEO: `useSeoMeta` на каждой странице, серверный рендер статей блога.
- **i18n в два слоя:** статические строки UI — `@nuxtjs/i18n` (`ru.json`/`en.json`/`ar.json`, дефолт ru, стратегия `prefix_except_default`: `/`, `/en/...`, `/ar/...`, автоматический hreflang); контент из БД — колонки-переводы в одной строке (`title_ru/title_en/title_ar`), API принимает `?lang=` и возвращает разрешённый текст с fallback на ru.
- **RTL:** `@nuxtjs/i18n` locale config (`dir: 'rtl'` для ar) + `useLocaleHead` проставляет `lang`/`dir` на `<html>` уже при SSR (без мигания); CSS только на логических свойствах (`margin-inline-start`, `text-align: start`); арабский шрифт Noto Naskh Arabic/Amiri.
- **Админка без UI:** эндпоинты защищены заголовком `X-Admin-Token` (сравнение через `secrets.compare_digest`), управление контентом через FastAPI `/docs` + идемпотентный сид-скрипт.
- **Docker:** dev — `db` (postgres:16-alpine, healthcheck) → `backend` (uvicorn --reload, `alembic upgrade head` в entrypoint) → `frontend` (`nuxt dev` на 3000; браузер ходит в бекенд напрямую через CORS — devProxy Nitro ломает POST-body). Прод — `nuxt build` → node-сервер `.output/server` в контейнере; nginx на порту 80 проксирует `/` → nuxt, `/api` → backend.
- **Дизайн-токены:** `--color-primary: #14532d` (зелёный), `--color-accent: #C9A227` (золотой), белый фон, тайловый исламский SVG-паттерн в hero и футере.

## Модели БД (SQLAlchemy 2 + Alembic)

- `Service(id, slug, order, icon, title_*, description_*, is_active)`
- `Article(id, slug, title_*, excerpt_*, body_* (markdown), cover_image?, published_at, is_published)`
- `Testimonial(id, author_name, author_role_*, text_*, order, is_active)`
- `ContactSubmission(id, name, phone, email, message, created_at, is_processed)`

## API (`/api`)

| Метод | Путь | Auth |
|---|---|---|
| GET | `/api/health` | — |
| GET | `/api/services?lang=` | — |
| GET | `/api/articles?lang=&page=`, `/api/articles/{slug}?lang=` | — |
| GET | `/api/testimonials?lang=` | — |
| POST | `/api/contact` | — |
| CRUD | `/api/admin/articles…`, `/api/admin/testimonials…`, GET `/api/admin/contact-submissions` | `X-Admin-Token` |

## Todo по фазам

### Фаза 0 — Каркас репозитория
- [x] Создать `plan.md` с планом проекта
- [x] Монорепо-структура, `.gitignore`, `.env.example`, `README.md`, `git init`
- [x] `docker-compose.yml` с сервисом `db` (postgres:16-alpine, volume, healthcheck); проверить `docker compose up db`

### Фаза 1 — Скелет бекенда
- [x] `pyproject.toml`, `config.py` (pydantic-settings), `db.py`, `main.py` с CORS и `GET /api/health` (SELECT 1)
- [x] `backend/Dockerfile` + сервис в compose (entrypoint: `alembic upgrade head && uvicorn --reload`)
- [x] Проверка: `curl localhost:8000/api/health` → `{"status":"ok","db":"ok"}`

### Фаза 2 — Модели, миграции, сид
- [x] `models.py` (4 таблицы), Alembic init + первая миграция
- [x] `seed.py` (идемпотентный, upsert по slug): 7 услуг из ТЗ, 2–3 статьи (RU полностью, EN/AR частично — для проверки fallback), 3 отзыва
- [x] Проверка: запуск сида дважды — без дублей

### Фаза 3 — Публичное API
- [x] Хелпер разрешения языка (`lang` → fallback ru); роутеры services, articles (список + slug, только published, пагинация), testimonials
- [x] `POST /api/contact` с валидацией, запись в БД
- [x] Проверка: `?lang=ar` отдаёт арабский где есть, иначе ru; contact → 201 и строка в БД

### Фаза 4 — Админ-эндпоинты
- [x] Зависимость `require_admin_token`; CRUD статей/отзывов, просмотр заявок
- [x] Проверка: без токена 401; через `/docs` с токеном создать статью → видна в публичном API

### Фаза 5 — Скелет фронта (Nuxt 3) + i18n + RTL
- [x] Nuxt 3 скаффолд, `frontend/Dockerfile` (dev), сервис в compose, `runtimeConfig.apiBase` (server: `http://backend:8000`, client dev: `http://localhost:8000/api` через CORS, prod: `/api` через nginx)
- [x] `layouts/default.vue` с `AppHeader`/`AppFooter`, `LanguageSwitcher`; страницы-заглушки в `pages/` (index, services, about, blog/index, blog/[slug], contacts)
- [x] `@nuxtjs/i18n`: ru/en/ar, `prefix_except_default`, `dir: rtl` для ar, `useLocaleHead` → `<html lang/dir>` при SSR; CSS-токены на логических свойствах, арабский шрифт
- [x] Проверка: `/ar` рендерится сразу в RTL (view-source содержит `dir="rtl"` и арабский текст — без мигания)

### Фаза 6 — Страницы
- [x] Composable `useApi` (обёртка `useFetch`: apiBase, текущая локаль, loading/error)
- [x] **Услуги**: сетка `ServiceCard` — все 7 услуг из ТЗ (шариатское соответствие; договоры мурабаха/мудараба/вадия/вакаля/иджара; сопровождение исламских финансовых продуктов; создание и аудит фондов; регистрация компаний по шариату; сопровождение инвестпроектов; обучение сотрудников)
- [x] **Контакты**: адрес, телефон/WhatsApp (`wa.me`)/Telegram, iframe Google-карты, `ContactForm` → `/api/contact` с success/error UI
- [x] **Блог**: список с пагинацией + страница статьи `blog/[slug]` (markdown через `marked` с санитизацией, рендер на сервере)
- [x] **О компании**: миссия/ценности, соответствие AAOIFI, команда (юристы, шариатские консультанты), опыт/кейсы
- [x] **Главная**: hero (название RU/EN, слоган «Юридические услуги в сфере исламских финансов», CTA «Получить консультацию» → форма, «Связаться по WhatsApp» → wa.me), секции: услуги-превью, «Почему исламские финансы», «Преимущества компании», сертификаты/лицензии, отзывы, контакты/карта
- [x] Проверка: все страницы на 3 языках; отправка формы; fallback текста статей; view-source статьи блога содержит готовый HTML-контент

### Фаза 7 — Полировка и SEO
- [x] Исламские SVG-паттерны, hover-состояния, адаптив (360/768/1280)
- [x] `useSeoMeta` на каждой странице (title/description/og на текущем языке), hreflang через i18n, favicon, страница 404, `robots.txt` + sitemap
- [x] Состояния загрузки/ошибки/пусто для всех запросов

### Фаза 8 — Прод-сборка
- [x] Multi-stage Dockerfile фронта (`nuxt build` → `node .output/server/index.mjs`), `nginx/nginx.conf` (`/` → nuxt:3000, `/api` → backend:8000, gzip), `docker-compose.prod.yml`
- [x] Проверка: `docker compose -f docker-compose.yml -f docker-compose.prod.yml up --build` → сайт на `localhost:80`, deep-link `/blog/slug` и `/ar/...` отдают серверный HTML

## Верификация (end-to-end)

1. `docker compose up --build` — три сервиса healthy, бек ждёт healthcheck БД.
2. `curl localhost:8000/api/health` → `{"status":"ok","db":"ok"}`.
3. Сид дважды — идемпотентен, без дублей.
4. `curl "localhost:8000/api/articles?lang=ar"` — переводы с fallback на ru.
5. POST `/api/contact` → 201, заявка видна через `GET /api/admin/contact-submissions` с токеном.
6. Админ-CRUD: без токена 401, с токеном статья появляется в блоге.
7. **SSR:** `curl localhost:3000/blog/<slug>` (и `/ar/...`) возвращает готовый HTML со статьёй, заголовками и `dir="rtl"` для арабского — не пустой div.
8. Браузер: все 5 страниц, RU→EN→AR (URL меняется на `/en/...`, `/ar/...`), зеркальный RTL, арабский шрифт, wa.me открывается, карта грузится, форма показывает успех.
9. Прод: refresh на deep-route работает через nginx, страницы отдаются с сервера Nuxt.
