<script setup lang="ts">
import { marked } from 'marked'
import type { Article } from '~/types'

const route = useRoute()
const localePath = useLocalePath()
const { locale } = useI18n()
const { t } = useSite()

const slug = computed(() => String(route.params.slug))
const { data: article, error } = await useApi<Article>(`/articles/${slug.value}`)

if (error.value || !article.value) {
  throw createError({ statusCode: 404, statusMessage: 'Article not found', fatal: true })
}

/** Markdown из админки. Разметку пишет владелец сайта — доверенный источник. */
const html = computed(() => (article.value?.body ? marked.parse(article.value.body) : ''))

const dateLabel = computed(() => {
  const iso = article.value?.published_at
  if (!iso) return ''
  return new Intl.DateTimeFormat(locale.value === 'ar' ? 'ar' : locale.value, {
    day: 'numeric', month: 'long', year: 'numeric',
  }).format(new Date(iso))
})

useSeoMeta({
  title: () => article.value?.title || '',
  description: () => article.value?.excerpt || '',
  ogTitle: () => article.value?.title || '',
  ogDescription: () => article.value?.excerpt || '',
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
          <div class="meta">
            <NuxtLink :to="localePath('/blog')" class="link-arrow">{{ t('blog.back') }}</NuxtLink>
            <span v-if="dateLabel">{{ dateLabel }}</span>
            <span v-if="article.read_minutes">{{ article.read_minutes }} мин</span>
          </div>
          <div class="prose" v-html="html" />
        </article>
      </div>
    </section>

    <SiteBand />
  </div>
</template>
