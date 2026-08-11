<script setup lang="ts">
const { t, list } = useSite()
const items = computed(() => list('advantage'))
</script>

<template>
  <section id="about" class="sec">
    <div class="wrap">
      <div class="head-row">
        <div>
          <span class="eyebrow">{{ t('about.eyebrow') }}</span>
          <h2 class="rv nl">{{ t('about.title') }}</h2>
        </div>
        <p class="lead rv" data-d="1">{{ t('about.lead') }}</p>
      </div>

      <div class="adv-grid">
        <div
          v-for="(a, i) in items"
          :key="a.id"
          class="adv rv"
          :data-d="i || undefined"
        >
          <div class="idx">{{ a.extra.index_label }}</div>
          <h4>{{ a.title }}</h4>
          <p>{{ a.text }}</p>
        </div>
      </div>
    </div>
  </section>
</template>
