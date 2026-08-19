export interface Service {
  id: number
  slug: string
  order: number
  icon: string | null
  is_featured: boolean
  link: string | null
  title: string
  description: string
  cta: string | null
  lang_resolved: string
}

export interface ContentItem {
  id: number
  section: string
  slug: string
  order: number
  title: string | null
  subtitle: string | null
  text: string | null
  extra: Record<string, any>
}

export interface ArticleListItem {
  id: number
  slug: string
  title: string
  excerpt: string
  category: string | null
  read_minutes: number | null
  cover_image: string | null
  published_at: string | null
  lang_resolved: string
}

export interface Article extends ArticleListItem {
  body: string
}

export interface ArticlePage {
  items: ArticleListItem[]
  total: number
  page: number
  page_size: number
}

export interface Book {
  id: number
  slug: string
  order: number
  title: string
  author: string | null
  description: string | null
  category: string | null
  cover_image: string | null
  /** Путь в хранилище: /media/books/… Пусто — файл ещё не загружен. */
  file_path: string | null
  file_size: number | null
  /** PDF, EPUB — подпись формата на кнопке. */
  file_format: string | null
  pages: number | null
  year: number | null
  published_at: string | null
  lang_resolved: string
}

export interface Podcast {
  id: number
  slug: string
  order: number
  episode: number | null
  title: string
  speaker: string | null
  description: string | null
  cover_image: string | null
  audio_path: string | null
  audio_size: number | null
  duration_seconds: number | null
  published_at: string | null
  lang_resolved: string
}

export interface Testimonial {
  id: number
  author_name: string
  author_role: string | null
  initials: string | null
  text: string
  order: number
  lang_resolved: string
}

export interface SitePayload {
  settings: Record<string, string>
  content: Record<string, ContentItem[]>
  services: Service[]
  testimonials: Testimonial[]
  articles: ArticleListItem[]
  books: Book[]
  podcasts: Podcast[]
  lang: string
}
