<script setup lang="ts">
const { t, list } = useSite()
const items = computed(() => list('case'))
</script>

<template>
  <section id="cases" class="sec">
    <div class="wrap">
      <div class="head-row">
        <div>
          <span class="eyebrow">{{ t('cases.eyebrow') }}</span>
          <h2 class="rv nl">{{ t('cases.title') }}</h2>
        </div>
        <p class="lead rv" data-d="1">{{ t('cases.lead') }}</p>
      </div>

      <div class="case-grid">
        <article
          v-for="(c, i) in items"
          :key="c.id"
          class="case rv"
          :data-d="i || undefined"
        >
          <div class="girih" />
          <div class="tagline">{{ c.extra.tagline }}</div>
          <h4>{{ c.title }}</h4>
          <p>{{ c.text }}</p>
          <div class="res">
            <b>{{ c.extra.result_value }}</b>
            <span>{{ c.extra.result_label }}</span>
          </div>
        </article>
      </div>
    </div>
  </section>
</template>
