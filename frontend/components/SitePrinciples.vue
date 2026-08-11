<script setup lang="ts">
const { t, list } = useSite()
const items = computed(() => list('principle'))
</script>

<template>
  <section id="why" class="sec sec--dark">
    <div class="girih" />
    <div class="wrap princ">
      <div>
        <span class="eyebrow">{{ t('why.eyebrow') }}</span>
        <h2 class="rv nl">{{ t('why.title') }}</h2>
        <p class="lead rv" data-d="1" style="margin-top: 20px">{{ t('why.lead') }}</p>
        <a href="#contracts" class="btn btn--gold rv" data-d="2" style="margin-top: 30px">
          {{ t('why.cta') }}
          <SiteIcon name="arrow" :size="17" />
        </a>
      </div>

      <div class="princ-list">
        <div
          v-for="(p, i) in items"
          :key="p.id"
          class="princ-item rv"
          :data-d="i || undefined"
        >
          <div class="k">{{ p.extra.arabic }}</div>
          <div>
            <h4>{{ p.title }}</h4>
            <p>{{ p.text }}</p>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>
