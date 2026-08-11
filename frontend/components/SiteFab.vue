<script setup lang="ts">
const { t } = useSite()
const showTop = ref(false)

function onScroll() {
  showTop.value = (window.scrollY || document.documentElement.scrollTop) > 700
}
onMounted(() => {
  window.addEventListener('scroll', onScroll, { passive: true })
  onScroll()
})
onUnmounted(() => window.removeEventListener('scroll', onScroll))

function toTop() {
  window.scrollTo({ top: 0, behavior: 'smooth' })
}
</script>

<template>
  <div class="fab">
    <a
      class="wa"
      :href="t('contact.whatsapp_url')"
      target="_blank"
      rel="noopener"
      aria-label="WhatsApp"
    ><SiteIcon name="whatsapp" :size="24" /></a>
    <button
      class="up"
      :class="{ on: showTop }"
      :aria-label="t('common.top', 'Наверх')"
      @click="toTop()"
    ><SiteIcon name="up" :size="24" /></button>
  </div>
</template>
