<script setup lang="ts">
const { t, site } = useSite()
const services = computed(() => site.value.services)
const pad = (n: number) => String(n).padStart(2, '0')
</script>

<template>
  <section id="services" class="sec">
    <div class="wrap">
      <div class="head-row">
        <div>
          <span class="eyebrow">{{ t('services.eyebrow') }}</span>
          <h2 class="rv nl">{{ t('services.title') }}</h2>
        </div>
        <p class="lead rv" data-d="1">{{ t('services.lead') }}</p>
      </div>

      <div class="svc-grid">
        <article
          v-for="(s, i) in services"
          :key="s.id"
          class="svc rv"
          :class="{ 'svc--wide': s.is_featured }"
          :data-d="Math.min(i, 6) || undefined"
        >
          <div v-if="s.is_featured" class="girih" />
          <span class="svc-n">{{ pad(i + 1) }}</span>
          <div class="svc-ico"><SiteIcon :name="s.icon" :size="25" /></div>
          <h3>{{ s.title }}</h3>
          <p>{{ s.description }}</p>
          <a v-if="s.cta" :href="s.link || '#contacts'" class="link-arrow">
            {{ s.cta }}
            <SiteIcon name="arrow" :size="15" />
          </a>
        </article>
      </div>
    </div>
  </section>
</template>
