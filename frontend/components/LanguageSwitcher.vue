<script setup lang="ts">
const { locale, locales } = useI18n()
const switchLocalePath = useSwitchLocalePath()
</script>

<template>
  <div class="lang">
    <NuxtLink
      v-for="l in locales"
      :key="l.code"
      :to="switchLocalePath(l.code)"
      :class="{ on: l.code === locale }"
    >{{ l.code.toUpperCase() }}</NuxtLink>
  </div>
</template>

<style>
/* Ссылки внутри .lang повторяют вид кнопок из макета. */
.lang a {
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.05em;
  padding: 6px 11px;
  border-radius: 99px;
  color: rgba(255, 255, 255, 0.7);
  transition: all 0.3s;
}
.lang a.on { background: var(--gold); color: #12200f; }
.lang a:not(.on):hover { color: #fff; background: rgba(255, 255, 255, 0.1); text-decoration: none; }
</style>
