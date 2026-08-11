/** Клиент админского API и описание редактируемых сущностей.
 *
 *  Админка работает только в браузере: токен лежит в localStorage и уходит
 *  заголовком X-Admin-Token. Серверного рендера у /admin нет, поэтому токен
 *  никогда не попадает в SSR-разметку.
 */

const TOKEN_KEY = 'sarakhsi_admin_token'

/** Языки берём из настроек i18n, чтобы новый язык появлялся в админке сам. */
export function useAdminLangs() {
  const { locales } = useI18n()
  return computed(() =>
    (unref(locales) as any[]).map((l) => ({ code: l.code as string, name: l.name as string })),
  )
}

export function useAdminToken() {
  return useState<string>('admin-token', () => '')
}

export function useAdmin() {
  const token = useAdminToken()
  const base = useRuntimeConfig().public.apiBase as string

  function restore(): void {
    if (import.meta.client) token.value = localStorage.getItem(TOKEN_KEY) || ''
  }

  function remember(value: string): void {
    token.value = value
    if (import.meta.client) localStorage.setItem(TOKEN_KEY, value)
  }

  function forget(): void {
    token.value = ''
    if (import.meta.client) localStorage.removeItem(TOKEN_KEY)
  }

  async function call<T>(path: string, options: Record<string, any> = {}): Promise<T> {
    return await $fetch<T>(`${base}/admin${path}`, {
      ...options,
      headers: { 'X-Admin-Token': token.value, ...(options.headers || {}) },
    })
  }

  /** Проверка токена: любой закрытый эндпоинт вернёт 401 при неверном значении. */
  async function check(value: string): Promise<boolean> {
    try {
      await $fetch(`${base}/admin/content/sections`, { headers: { 'X-Admin-Token': value } })
      return true
    } catch {
      return false
    }
  }

  return { token, call, check, restore, remember, forget }
}

/* ------------------------------------------------------------------ схемы */

export type FieldType = 'text' | 'area' | 'markdown' | 'number' | 'bool' | 'json' | 'date'

export interface FieldSpec {
  key: string
  label: string
  type: FieldType
  /** Поле переводимое: рядом лежат колонки key_en / key_ar / key_ky. */
  i18n?: boolean
  /** Имя колонки для русского, если оно не `key_ru` (например, `author_name`). */
  ruKey?: string
  hint?: string
  required?: boolean
}

export interface CollectionSpec {
  /** Путь внутри /api/admin. */
  endpoint: string
  title: string
  /** Поле, по которому подписывается строка списка. */
  label: string
  /** Поле для группировки/фильтра списка. */
  groupBy?: string
  fields: FieldSpec[]
}

/** Имя колонки конкретного языка. */
export function langField(spec: FieldSpec, lang: string): string {
  if (!spec.i18n) return spec.key
  if (lang === 'ru') return spec.ruKey ?? `${spec.key}_ru`
  return `${spec.key}_${lang}`
}

export const CONTENT_SPEC: CollectionSpec = {
  endpoint: '/content',
  title: 'Блоки страницы',
  label: 'slug',
  groupBy: 'section',
  fields: [
    { key: 'section', label: 'Секция', type: 'text', required: true,
      hint: 'Куда блок попадёт на странице: nav, faq, person, stat…' },
    { key: 'slug', label: 'Ключ', type: 'text', required: true },
    { key: 'order', label: 'Порядок', type: 'number' },
    { key: 'is_active', label: 'Показывать', type: 'bool' },
    { key: 'title', label: 'Заголовок', type: 'text', i18n: true },
    { key: 'subtitle', label: 'Подзаголовок', type: 'text', i18n: true },
    { key: 'text', label: 'Текст', type: 'area', i18n: true },
    { key: 'extra', label: 'Доп. данные', type: 'json',
      hint: 'Иконки, ссылки, числа. Словарь вида {"ru": …, "en": …} подставляется по языку.' },
  ],
}

export const SERVICES_SPEC: CollectionSpec = {
  endpoint: '/services',
  title: 'Услуги',
  label: 'title_ru',
  fields: [
    { key: 'slug', label: 'Ключ', type: 'text', required: true },
    { key: 'order', label: 'Порядок', type: 'number' },
    { key: 'icon', label: 'Иконка', type: 'text', hint: 'shield, doc, chart, fund, building, invest, book' },
    { key: 'link', label: 'Ссылка', type: 'text' },
    { key: 'is_featured', label: 'Крупная карточка', type: 'bool' },
    { key: 'is_active', label: 'Показывать', type: 'bool' },
    { key: 'title', label: 'Название', type: 'text', i18n: true, required: true },
    { key: 'description', label: 'Описание', type: 'area', i18n: true, required: true },
    { key: 'cta', label: 'Кнопка', type: 'text', i18n: true },
  ],
}

export const ARTICLES_SPEC: CollectionSpec = {
  endpoint: '/articles',
  title: 'Статьи',
  label: 'title_ru',
  fields: [
    { key: 'slug', label: 'Адрес статьи', type: 'text', required: true },
    { key: 'published_at', label: 'Дата публикации', type: 'date' },
    { key: 'read_minutes', label: 'Минут чтения', type: 'number' },
    { key: 'cover_image', label: 'Обложка (URL)', type: 'text' },
    { key: 'is_published', label: 'Опубликована', type: 'bool' },
    { key: 'title', label: 'Заголовок', type: 'text', i18n: true, required: true },
    { key: 'category', label: 'Рубрика', type: 'text', i18n: true },
    { key: 'excerpt', label: 'Аннотация', type: 'area', i18n: true, required: true },
    { key: 'body', label: 'Текст статьи', type: 'markdown', i18n: true, required: true,
      hint: 'Markdown: ## заголовки, списки, > цитаты, **жирный**' },
  ],
}

export const TESTIMONIALS_SPEC: CollectionSpec = {
  endpoint: '/testimonials',
  title: 'Отзывы',
  label: 'author_name',
  fields: [
    { key: 'order', label: 'Порядок', type: 'number' },
    { key: 'is_active', label: 'Показывать', type: 'bool' },
    { key: 'author_name', label: 'Автор', type: 'text', i18n: true, ruKey: 'author_name',
      required: true },
    { key: 'author_role', label: 'Должность / компания', type: 'text', i18n: true },
    { key: 'initials', label: 'Монограмма', type: 'text', i18n: true, ruKey: 'initials',
      hint: 'Две буквы в кружке аватара' },
    { key: 'text', label: 'Текст отзыва', type: 'area', i18n: true, required: true },
  ],
}
