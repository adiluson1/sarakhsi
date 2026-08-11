<script setup lang="ts">
import type { ArticleListItem } from '~/types'

const props = withDefaults(defineProps<{ items?: ArticleListItem[]; head?: boolean }>(), {
  head: true,
})

const { t, site } = useSite()
const localePath = useLocalePath()
const { locale } = useI18n()

const posts = computed(() => props.items ?? site.value.articles)

function formatDate(iso: string | null) {
  if (!iso) return ''
  return new Intl.DateTimeFormat(locale.value === 'ar' ? 'ar' : locale.value, {
    day: 'numeric', month: 'long', year: 'numeric',
  }).format(new Date(iso))
}
function meta(p: ArticleListItem) {
  const parts = [formatDate(p.published_at)]
  if (p.read_minutes) parts.push(`${p.read_minutes} ${locale.value === 'en' ? 'min' : 'мин'}`)
  return parts.filter(Boolean).join(' · ')
}
</script>

<template>
  <section id="blog" class="sec">
    <div class="wrap">
      <div v-if="head" class="head-row">
        <div>
          <span class="eyebrow">{{ t('blog.eyebrow') }}</span>
          <h2 class="rv nl">{{ t('blog.title') }}</h2>
        </div>
        <NuxtLink :to="localePath('/blog')" class="btn btn--line rv" data-d="1">
          {{ t('blog.cta_all') }}
          <SiteIcon name="arrow" :size="17" />
        </NuxtLink>
      </div>

      <p v-if="!posts.length" class="state">{{ t('blog.empty') }}</p>

      <div v-else class="post-grid">
        <article
          v-for="(p, i) in posts"
          :key="p.id"
          class="post rv"
          :data-d="Math.min(i, 6) || undefined"
        >
          <NuxtLink :to="localePath(`/blog/${p.slug}`)" class="post-cover">
            <div class="girih" />
            <span v-if="p.category" class="cat">{{ p.category }}</span>
          </NuxtLink>
          <div class="post-b">
            <time :datetime="p.published_at || undefined">{{ meta(p) }}</time>
            <h4>{{ p.title }}</h4>
            <p>{{ p.excerpt }}</p>
            <NuxtLink :to="localePath(`/blog/${p.slug}`)" class="link-arrow">
              {{ t('common.read') }}
              <SiteIcon name="arrow" :size="15" />
            </NuxtLink>
          </div>
        </article>
      </div>
    </div>
  </section>
</template>
