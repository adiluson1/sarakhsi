<script setup lang="ts">
const { t } = useSite()

useSeoMeta({
  title: () => t('seo.title'),
  description: () => t('seo.description'),
  ogTitle: () => t('seo.title'),
  ogDescription: () => t('seo.description'),
  ogType: 'website',
})
</script>

<template>
  <div>
    <SiteHero />
    <SiteStats />
    <SiteServices />
    <SitePrinciples />
    <SiteContracts />
    <SiteAdvantages />
    <SiteTeam />
    <SiteMarquee />
    <SiteCases />
    <SiteTestimonials />
    <SiteBlog />
    <SiteMaterials />
    <SiteFaq />
    <SiteContacts />
    <SiteBand />
  </div>
</template>
