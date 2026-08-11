<script setup lang="ts">
const { list } = useSite()
const items = computed(() => list('accreditation'))
/** Дублируем список — бесконечная лента без стыка. */
const track = computed(() => [...items.value, ...items.value])
</script>

<template>
  <div v-if="items.length" class="marq" aria-hidden="true">
    <div class="marq-track">
      <span v-for="(a, i) in track" :key="i" class="marq-item">
        <SiteIcon name="shield" :size="22" />{{ a.title }}
      </span>
    </div>
  </div>
</template>
