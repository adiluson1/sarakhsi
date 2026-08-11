<script setup lang="ts">
const { t, list } = useSite()
const items = computed(() => list('faq'))
</script>

<template>
  <section v-if="items.length" class="sec sec--sand">
    <div class="wrap" style="max-width: 960px">
      <span class="eyebrow">{{ t('faq.eyebrow') }}</span>
      <h2 class="rv nl" style="margin-bottom: 36px">{{ t('faq.title') }}</h2>
      <div class="faq rv" data-d="1">
        <details v-for="f in items" :key="f.id" :open="!!f.extra.open">
          <summary>{{ f.title }}</summary>
          <div class="ans">{{ f.text }}</div>
        </details>
      </div>
    </div>
  </section>
</template>
