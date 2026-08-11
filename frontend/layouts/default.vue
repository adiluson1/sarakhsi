<script setup lang="ts">
const { t } = useSite()
const { locale } = useI18n()

useSeoMeta({
  titleTemplate: (title) => (title ? `${title} · ${t('brand.name_full')}` : t('seo.title')),
  ogSiteName: () => t('brand.name_full'),
  ogLocale: () => locale.value,
})
</script>

<template>
  <div class="layout">
    <ClientOnly><SiteFx /></ClientOnly>
    <AppHeader />
    <main>
      <slot />
    </main>
    <AppFooter />
    <SiteFab />
  </div>
</template>

<style scoped>
.layout {
  min-block-size: 100dvh;
  display: flex;
  flex-direction: column;
}
main {
  flex: 1;
}
</style>
