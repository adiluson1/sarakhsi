<script setup lang="ts">
const { t, list, href } = useSite()
const localePath = useLocalePath()
const route = useRoute()

const isHome = computed(() => route.path === localePath('/'))
/** Якорь главной, внутренняя страница (`/library`) или внешний адрес — все три случая. */
const linkTo = (h: string) => {
  if (h.startsWith('#')) return isHome.value ? h : localePath('/') + h
  return h.startsWith('/') ? localePath(h) : h
}

const links = (col: number) => list('footer_link').filter((i) => Number(i.extra.col) === col)
const contactRows = computed(() => [
  { label: t('contact.phone'), href: t('contact.phone_href') },
  { label: t('contact.email'), href: `mailto:${t('contact.email')}` },
  { label: 'WhatsApp', href: t('contact.whatsapp_url') },
  { label: 'Telegram', href: t('contact.telegram_url') },
])
const socials = computed(() => list('social'))
</script>

<template>
  <footer class="foot">
    <div class="girih" />
    <div class="wrap foot-in">
      <div class="foot-top">
        <div>
          <NuxtLink :to="localePath('/')" class="brand">
            <svg class="brand-mark" viewBox="0 0 100 100" fill="none" aria-hidden="true">
              <rect width="100" height="100" rx="24" fill="#0F3C2D" />
              <path d="M50 16 L84 50 L50 84 L16 50 Z" stroke="#C9A227" stroke-width="3" />
              <path d="M50 30 L70 50 L50 70 L30 50 Z" stroke="#E4C56A" stroke-width="2.4" />
              <circle cx="50" cy="50" r="6" fill="#C9A227" />
            </svg>
            <span class="brand-txt">
              <b>{{ t('brand.name_full') }}</b>
              <span>{{ t('brand.sub') }}</span>
            </span>
          </NuxtLink>
          <p class="foot-about">{{ t('footer.about') }}</p>
        </div>

        <div>
          <h5>{{ t('footer.col1') }}</h5>
          <ul>
            <li v-for="l in links(1)" :key="l.id">
              <a :href="linkTo(l.extra.href)">{{ l.title }}</a>
            </li>
          </ul>
        </div>

        <div>
          <h5>{{ t('footer.col2') }}</h5>
          <ul>
            <li v-for="l in links(2)" :key="l.id">
              <a :href="linkTo(l.extra.href)">{{ l.title }}</a>
            </li>
          </ul>
        </div>

        <div>
          <h5>{{ t('footer.col3') }}</h5>
          <ul>
            <li v-for="(c, i) in contactRows" :key="i">
              <a :href="c.href" :target="c.href.startsWith('http') ? '_blank' : undefined" rel="noopener">
                {{ c.label }}
              </a>
            </li>
          </ul>
          <div class="socials" style="margin-top: 20px">
            <a
              v-for="s in socials"
              :key="s.id"
              :href="href(s.extra)"
              :aria-label="s.title || ''"
              target="_blank"
              rel="noopener"
            ><SiteIcon :name="s.extra.icon" :size="17" /></a>
          </div>
        </div>
      </div>

      <div class="foot-bottom">
        <span>{{ t('footer.copyright') }}</span>
        <span>{{ t('footer.location') }}</span>
      </div>
    </div>
  </footer>
</template>
