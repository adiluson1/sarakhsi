<script setup lang="ts">
const { t, list } = useSite()
const facts = computed(() => list('hero_fact'))
const chips = computed(() => list('hero_chip'))
</script>

<template>
  <section id="top" class="hero">
    <div class="girih" />
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <span class="hero-badge"><i />{{ t('hero.badge') }}</span>
        <h1>
          {{ t('hero.title_line1') }}<br>
          {{ t('hero.title_line2') }} <em>{{ t('hero.title_accent') }}</em>
        </h1>
        <div class="hero-en">{{ t('hero.subtitle') }}</div>
        <p class="hero-lead">{{ t('hero.lead') }}</p>

        <div class="hero-cta">
          <a href="#contacts" class="btn btn--gold">
            {{ t('cta.consult') }}
            <SiteIcon name="arrow" :size="17" />
          </a>
          <a
            :href="t('contact.whatsapp_url')"
            target="_blank"
            rel="noopener"
            class="btn btn--ghost"
          >
            <SiteIcon name="whatsapp" :size="17" />
            {{ t('cta.whatsapp') }}
          </a>
        </div>

        <div class="hero-mini">
          <div v-for="f in facts" :key="f.id">
            <SiteIcon :name="f.extra.icon" :size="16" />{{ f.title }}
          </div>
        </div>
      </div>

      <div class="hero-art" aria-hidden="true">
        <svg viewBox="0 0 500 500">
          <defs>
            <linearGradient id="heroG1" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stop-color="#E4C56A" />
              <stop offset="100%" stop-color="#C9A227" stop-opacity=".25" />
            </linearGradient>
            <linearGradient id="heroG2" x1="0" y1="1" x2="1" y2="0">
              <stop offset="0%" stop-color="#5FA98A" />
              <stop offset="100%" stop-color="#1B7A57" stop-opacity=".3" />
            </linearGradient>
            <radialGradient id="heroGlow">
              <stop offset="0%" stop-color="#1B7A57" stop-opacity=".9" />
              <stop offset="100%" stop-color="#1B7A57" stop-opacity="0" />
            </radialGradient>
          </defs>
          <circle class="glow" cx="250" cy="250" r="160" fill="url(#heroGlow)" />
          <g class="spin" fill="none" stroke="url(#heroG1)" stroke-width="1.2">
            <circle cx="250" cy="250" r="215" />
            <circle cx="250" cy="250" r="196" stroke-dasharray="2 9" />
            <g stroke-width="1.4">
              <path d="M250 55 L445 250 L250 445 L55 250 Z" />
              <path d="M113 113 L387 113 L387 387 L113 387 Z" />
            </g>
          </g>
          <g class="spin-r" fill="none" stroke="url(#heroG2)" stroke-width="1.3">
            <path d="M250 95 L405 250 L250 405 L95 250 Z" />
            <path d="M141 141 L359 141 L359 359 L141 359 Z" />
            <circle cx="250" cy="250" r="128" stroke-dasharray="4 7" />
          </g>
          <g class="spin" fill="none" stroke="#C9A227" stroke-width="1.6" opacity=".85">
            <path d="M250 150 L350 250 L250 350 L150 250 Z" />
            <path d="M179 179 L321 179 L321 321 L179 321 Z" />
            <circle cx="250" cy="250" r="72" />
            <path d="M250 178 L302 250 L250 322 L198 250 Z" />
          </g>
          <circle cx="250" cy="250" r="34" fill="#0B2E22" stroke="#C9A227" stroke-width="1.5" />
          <text
            x="250" y="262" text-anchor="middle"
            font-family="Amiri, serif" font-size="30" fill="#E4C56A"
          >{{ t('hero.emblem_letter') }}</text>
        </svg>

        <div v-for="c in chips" :key="c.id" class="hero-chip" :class="c.extra.pos">
          <b>{{ c.title }}</b>{{ c.text }}
        </div>
      </div>
    </div>

    <div class="scroll-hint"><i />{{ t('hero.scroll') }}</div>
  </section>
</template>
