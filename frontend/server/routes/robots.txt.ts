// robots.txt отдаётся маршрутом, а не статикой: адрес сайта берётся из
// runtimeConfig, чтобы домен задавался только в .env.
export default defineEventHandler((event) => {
  const site = useRuntimeConfig().public.siteUrl as string
  setHeader(event, 'Content-Type', 'text/plain; charset=utf-8')
  return [
    'User-agent: *',
    'Allow: /',
    'Disallow: /admin',
    '',
    `Sitemap: ${site}/sitemap.xml`,
    '',
  ].join('\n')
})
