<script setup lang="ts">
const { t } = useSite()
</script>

<template>
  <section class="band">
    <div class="girih" />
    <div class="wrap">
      <h2 class="rv nl">{{ t('band.title') }}</h2>
      <p class="rv" data-d="1">{{ t('band.text') }}</p>
      <div class="row rv" data-d="2">
        <a href="#contacts" class="btn btn--gold">
          {{ t('band.cta') }}
          <SiteIcon name="arrow" :size="17" />
        </a>
        <a
          :href="t('contact.whatsapp_url')"
          target="_blank"
          rel="noopener"
          class="btn btn--ghost"
        >{{ t('cta.whatsapp_full') }}</a>
      </div>
    </div>
  </section>
</template>
