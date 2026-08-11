<script setup lang="ts">
const { t, list } = useSite()
const people = computed(() => list('person'))
</script>

<template>
  <section class="sec sec--sand">
    <div class="wrap">
      <div class="head-row">
        <div>
          <span class="eyebrow">{{ t('team.eyebrow') }}</span>
          <h2 class="rv nl">{{ t('team.title') }}</h2>
        </div>
        <p class="lead rv" data-d="1">{{ t('team.lead') }}</p>
      </div>

      <div class="team-grid">
        <article
          v-for="(p, i) in people"
          :key="p.id"
          class="person rv"
          :data-d="i || undefined"
        >
          <div class="person-ph">
            <div class="girih" />
            <b>{{ p.extra.initials }}</b>
          </div>
          <div class="person-b">
            <h4>{{ p.title }}</h4>
            <div class="role">{{ p.subtitle }}</div>
            <p>{{ p.text }}</p>
          </div>
        </article>
      </div>
    </div>
  </section>
</template>
