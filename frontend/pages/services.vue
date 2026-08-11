<script setup lang="ts">
/** Страница-якорь: разделы живут на одностраничнике. */
const localePath = useLocalePath()
await navigateTo(localePath('/') + '#services', { redirectCode: 301 })
</script>

<template><div /></template>
