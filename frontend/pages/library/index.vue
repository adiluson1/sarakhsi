<script setup lang="ts">
import type { Book } from '~/types'

const { t } = useSite()
const { data, pending } = useApi<Book[]>('/books')

useSeoMeta({
  title: () => t('library.eyebrow'),
  description: () => t('library.lead'),
})
</script>

<template>
  <div>
    <header class="page-head">
      <div class="girih" />
      <div class="wrap">
        <span class="eyebrow">{{ t('library.eyebrow') }}</span>
        <h1 class="nl">{{ t('library.title') }}</h1>
        <p>{{ t('library.lead') }}</p>
      </div>
    </header>

    <p v-if="pending && !data" class="state">…</p>
    <SiteLibrary v-else :items="data || []" />

    <SiteBand />
  </div>
</template>
