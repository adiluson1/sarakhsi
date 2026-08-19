import type { UseFetchOptions } from 'nuxt/app'
import type { ContentItem, SitePayload } from '~/types'

/** База API: на сервере — бекенд напрямую по docker-сети,
 *  в браузере — NUXT_PUBLIC_API_BASE (dev: http://localhost:8000/api, prod: /api через nginx). */
export function apiBase(): string {
  const config = useRuntimeConfig()
  return import.meta.server
    ? `${config.apiBaseServer}/api`
    : (config.public.apiBase as string)
}

/** База хранилища файлов. Всегда публичная: внутренний адрес бекенда не должен
 *  утечь в разметку SSR. Отдельной функцией — чтобы её можно было взять один раз
 *  в setup: из ленивого геттера (computed, useSeoMeta) контекст Nuxt уже недоступен. */
export function mediaBase(): string {
  return String(useRuntimeConfig().public.apiBase || '/api').replace(/\/api\/?$/, '')
}

/** Адрес файла в хранилище: книги, аудио, обложки. */
export function mediaUrl(path: string | null | undefined): string {
  if (!path) return ''
  if (/^https?:\/\//.test(path)) return path
  return mediaBase() + path
}

/** SSR-aware обёртка над useFetch; всегда передаёт текущую локаль. */
export function useApi<T>(path: string, options: UseFetchOptions<T> = {}) {
  // База считается сразу: внутри ленивого геттера URL контекст Nuxt недоступен.
  const url = `${apiBase()}${path}`
  const { locale } = useI18n()
  return useFetch<T>(url, {
    ...options,
    query: { lang: locale, ...(options.query || {}) },
    watch: [locale, ...((options.watch as any[]) || [])],
  } as UseFetchOptions<T>)
}

/** Клиентский POST (форма обратной связи). */
export async function apiPost<T>(path: string, body: unknown): Promise<T> {
  return await $fetch<T>(`${apiBase()}${path}`, { method: 'POST', body })
}

const EMPTY: SitePayload = {
  settings: {}, content: {}, services: [], testimonials: [], articles: [],
  books: [], podcasts: [], lang: 'ru',
}

/**
 * Весь редактируемый контент страницы одним SSR-запросом.
 * Данные приходят из БД, правятся через админку — в коде нет ни одной «зашитой» строки.
 */
export function useSite() {
  const { locale } = useI18n()

  const { data, pending, error, refresh } = useAsyncData<SitePayload>(
    'site-payload',
    () => $fetch<SitePayload>(`${apiBase()}/site`, { query: { lang: locale.value } }),
    { watch: [locale], default: () => EMPTY },
  )

  const site = computed<SitePayload>(() => data.value || EMPTY)

  /** Значение настройки по ключу (site_settings). */
  const t = (key: string, fallback = ''): string => site.value.settings[key] ?? fallback

  /** Список блоков секции (content_items). */
  const list = (section: string): ContentItem[] => site.value.content[section] || []

  /** Один блок секции по slug. */
  const one = (section: string, slug: string): ContentItem | undefined =>
    list(section).find((i) => i.slug === slug)

  /** Разрешает ссылку из extra: href_key -> значение настройки, href -> как есть. */
  const href = (extra: Record<string, any> | undefined): string => {
    if (!extra) return '#'
    if (extra.href_key) return t(extra.href_key, '#')
    if (extra.href) return extra.href
    if (extra.value_key && extra.href_prefix) return extra.href_prefix + t(extra.value_key)
    return '#'
  }

  /** Значение карточки контактов: value_key -> настройка. */
  const value = (extra: Record<string, any> | undefined): string =>
    extra?.value_key ? t(extra.value_key) : (extra?.value ?? '')

  return { site, settings: computed(() => site.value.settings), t, list, one, href, value, pending, error, refresh }
}
