export default defineNuxtConfig({
  compatibilityDate: '2026-07-01',
  modules: ['@nuxtjs/i18n'],

  css: ['~/assets/styles/tokens.css', '~/assets/styles/site.css'],

  // Код примонтирован с хоста через bind-mount: события файловой системы внутрь
  // контейнера не доходят, без опроса hot reload молча отдаёт старую версию,
  // а новые файлы страниц вообще не попадают в маршруты.
  vite: {
    server: { watch: { usePolling: true, interval: 400 } },
  },
  watchers: {
    chokidar: { usePolling: true, interval: 400 },
  },

  runtimeConfig: {
    // SSR-запросы идут напрямую в бекенд по docker-сети
    apiBaseServer: process.env.NUXT_API_BASE_SERVER || 'http://localhost:8000',
    public: {
      // dev: http://localhost:8000/api (CORS), prod: /api через nginx
      apiBase: '/api',
      // Канонический адрес сайта: hreflang, sitemap.xml, robots.txt.
      siteUrl: 'https://www.sarakhsi.kg',
    },
  },

  i18n: {
    strategy: 'prefix_except_default',
    defaultLocale: 'ru',
    locales: [
      { code: 'ru', language: 'ru-RU', name: 'Русский', dir: 'ltr', file: 'ru.json' },
      { code: 'en', language: 'en-US', name: 'English', dir: 'ltr', file: 'en.json' },
      { code: 'ar', language: 'ar', name: 'العربية', dir: 'rtl', file: 'ar.json' },
      { code: 'ky', language: 'ky-KG', name: 'Кыргызча', dir: 'ltr', file: 'ky.json' },
    ],
    detectBrowserLanguage: {
      useCookie: true,
      cookieKey: 'sarakhsi_locale',
      redirectOn: 'root',
    },
    baseUrl: process.env.NUXT_PUBLIC_SITE_URL || 'https://www.sarakhsi.kg',
  },

  app: {
    head: {
      htmlAttrs: { lang: 'ru' },
      meta: [
        { name: 'viewport', content: 'width=device-width, initial-scale=1' },
        { name: 'theme-color', content: '#0B2E22' },
      ],
      link: [
        { rel: 'icon', type: 'image/svg+xml', href: '/favicon.svg' },
        { rel: 'preconnect', href: 'https://fonts.googleapis.com' },
        { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' },
        {
          rel: 'stylesheet',
          href:
            'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700' +
            '&family=Inter:wght@300;400;500;600;700&family=Amiri:wght@400;700&display=swap',
        },
      ],
    },
  },
})
