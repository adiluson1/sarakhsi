<script setup lang="ts">
import type { Podcast } from '~/types'

const { t } = useSite()
const { data, pending } = useApi<Podcast[]>('/podcasts')

useSeoMeta({
  title: () => t('podcasts.eyebrow'),
  description: () => t('podcasts.lead'),
})
</script>

<template>
  <div>
    <header class="page-head">
      <div class="girih" />
      <div class="wrap">
        <span class="eyebrow">{{ t('podcasts.eyebrow') }}</span>
        <h1 class="nl">{{ t('podcasts.title') }}</h1>
        <p>{{ t('podcasts.lead') }}</p>
      </div>
    </header>

    <p v-if="pending && !data" class="state">…</p>
    <SitePodcasts v-else :items="data || []" />

    <SiteBand />
  </div>
</template>
