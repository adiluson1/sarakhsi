export default defineEventHandler(async (event) => {
  const config = useRuntimeConfig()
  const site = config.public.siteUrl as string
  const locales = ['', '/en', '/ar', '/ky']
  const staticPages = ['', '/services', '/about', '/blog', '/library', '/podcasts', '/contacts']

  let slugs: string[] = []
  try {
    const data = await $fetch<{ items: { slug: string }[] }>(
      `${config.apiBaseServer}/api/articles`,
      { query: { page_size: 50 } },
    )
    slugs = data.items.map((a) => a.slug)
  } catch {
    // API недоступно — отдаём sitemap только со статическими страницами
  }

  const urls: string[] = []
  for (const prefix of locales) {
    for (const page of staticPages) urls.push(`${site}${prefix}${page}`)
    for (const slug of slugs) urls.push(`${site}${prefix}/blog/${slug}`)
  }

  const xml =
    `<?xml version="1.0" encoding="UTF-8"?>\n` +
    `<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n` +
    urls.map((u) => `  <url><loc>${u}</loc></url>`).join('\n') +
    `\n</urlset>`

  setHeader(event, 'Content-Type', 'application/xml')
  return xml
})
