<script setup lang="ts">
import { marked } from 'marked'
import type { Article } from '~/types'

const route = useRoute()
const localePath = useLocalePath()
const { t } = useSite()
const { formatDate } = useMediaFormat()

const slug = computed(() => String(route.params.slug))
const { data: article, error } = await useApi<Article>(`/articles/${slug.value}`)

if (error.value || !article.value) {
  throw createError({ statusCode: 404, statusMessage: 'Article not found', fatal: true })
}

/** Markdown из админки. Разметку пишет владелец сайта — доверенный источник. */
const html = computed(() => (article.value?.body ? marked.parse(article.value.body) : ''))

const dateLabel = computed(() => formatDate(article.value?.published_at || null))

/* Адреса считаем от баз, взятых прямо здесь, в setup: useRuntimeConfig внутри
   computed или геттера useSeoMeta падает — контекста Nuxt там уже нет. */
const storageBase = mediaBase()
const siteUrl = String(useRuntimeConfig().public.siteUrl || '').replace(/\/$/, '')

const isAbsolute = (path: string) => /^https?:\/\//.test(path)

const coverUrl = computed(() => {
  const cover = article.value?.cover_image
  if (!cover) return ''
  return isAbsolute(cover) ? cover : storageBase + cover
})

/** Обложка для соцсетей: адрес должен быть абсолютным, иначе превью не соберётся. */
const ogImage = computed(() => {
  const url = coverUrl.value
  if (!url) return undefined
  return isAbsolute(url) ? url : siteUrl + url
})

useSeoMeta({
  title: () => article.value?.title || '',
  description: () => article.value?.excerpt || '',
  ogTitle: () => article.value?.title || '',
  ogDescription: () => article.value?.excerpt || '',
  ogImage: () => ogImage.value,
  ogType: 'article',
})
</script>

<template>
  <div v-if="article">
    <header class="page-head">
      <div class="girih" />
      <div class="wrap">
        <span class="eyebrow">{{ article.category || t('blog.eyebrow') }}</span>
        <h1>{{ article.title }}</h1>
        <p>{{ article.excerpt }}</p>
      </div>
    </header>

    <section class="sec">
      <div class="wrap">
        <article class="article">
          <figure v-if="article.cover_image" class="article-cover">
            <img :src="coverUrl" :alt="article.title">
          </figure>
          <div class="meta">
            <NuxtLink :to="localePath('/blog')" class="link-arrow">{{ t('blog.back') }}</NuxtLink>
            <span v-if="dateLabel">{{ dateLabel }}</span>
            <span v-if="article.read_minutes">{{ article.read_minutes }} {{ t('blog.min') }}</span>
          </div>
          <div class="prose" v-html="html" />
        </article>
      </div>
    </section>

    <SiteBand />
  </div>
</template>
