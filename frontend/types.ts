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
  lang: string
}
