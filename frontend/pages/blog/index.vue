<script setup lang="ts">
import type { ArticlePage } from '~/types'

const { t } = useSite()
const page = ref(1)

const { data, pending } = useApi<ArticlePage>('/articles', {
  query: computed(() => ({ page: page.value, page_size: 9 })),
  watch: [page],
})

const totalPages = computed(() =>
  data.value ? Math.max(1, Math.ceil(data.value.total / data.value.page_size)) : 1,
)

useSeoMeta({
  title: () => t('blog.eyebrow'),
  description: () => t('blog.title').replace(/\n/g, ' '),
})
</script>

<template>
  <div>
    <header class="page-head">
      <div class="girih" />
      <div class="wrap">
        <span class="eyebrow">{{ t('blog.eyebrow') }}</span>
        <h1 class="nl">{{ t('blog.title') }}</h1>
        <p>{{ t('services.lead') }}</p>
      </div>
    </header>

    <p v-if="pending && !data" class="state">…</p>

    <SiteBlog v-else :items="data?.items || []" :head="false" />

    <div v-if="totalPages > 1" class="wrap">
      <div class="pager">
        <button :disabled="page === 1" @click="page = page - 1">←</button>
        <button
          v-for="p in totalPages"
          :key="p"
          :class="{ on: p === page }"
          @click="page = p"
        >{{ p }}</button>
        <button :disabled="page === totalPages" @click="page = page + 1">→</button>
      </div>
    </div>

    <SiteBand />
  </div>
</template>
