<script setup lang="ts">
const { list } = useSite()
const stats = computed(() => list('stat'))
</script>

<template>
  <section v-if="stats.length" class="stats">
    <div class="girih" />
    <div class="wrap">
      <div class="stats-in">
        <div
          v-for="(s, i) in stats"
          :key="s.id"
          class="stat rv"
          :data-d="i || undefined"
        >
          <b :data-count="s.extra.value" :data-suffix="s.extra.suffix || ''">0</b>
          <span>{{ s.title }}</span>
        </div>
      </div>
    </div>
  </section>
</template>
