<script setup lang="ts">
const { t, list } = useSite()
const localePath = useLocalePath()
const route = useRoute()
const open = ref(false)

const navItems = computed(() => list('nav'))
/** На главной ведём к якорям, с внутренних страниц — на главную с якорем. */
const isHome = computed(() => route.path === localePath('/'))
const linkTo = (href: string) => (isHome.value ? href : localePath('/') + href)
/** Пункт-страница (`/library`), а не якорь главной: такие ведём через роутер. */
const isPage = (href: string) => !!href && !href.startsWith('#')

/* Длина пунктов меню зависит от языка, поэтому фиксированный брейкпоинт не годится:
   кыргызский и арабский шире русского и вылезают за контейнер. Меряем фактическую
   ширину строки и прячем меню в бургер, когда оно перестаёт помещаться. */
const hdrIn = ref<HTMLElement | null>(null)
/** Меню убрано в бургер. */
const compact = ref(false)
/** Меню осталось, но набрано плотнее — промежуточная ступень перед бургером. */
const tight = ref(false)
/** Нужная ширина в обычной и плотной раскладке: от размера окна не зависит. */
let needNormal = 0
let needTight = 0

/** Своя ширина элемента: сумма детей с зазорами — она не «сжимается» вместе с flex. */
function contentWidth(el: HTMLElement): number {
  const kids = [...el.children].filter((k) => (k as HTMLElement).offsetWidth > 0)
  if (!kids.length) return el.offsetWidth
  const gap = parseFloat(getComputedStyle(el).columnGap) || 0
  const sum = kids.reduce((acc, k) => acc + (k as HTMLElement).offsetWidth, 0)
  return sum + gap * (kids.length - 1)
}

/** Место под содержимое: clientWidth включает горизонтальные отступы .wrap. */
function available(el: HTMLElement): number {
  const cs = getComputedStyle(el)
  return el.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight)
}

/** Ширина строки шапки целиком, как она есть сейчас. */
function rowWidth(el: HTMLElement): number {
  const gap = parseFloat(getComputedStyle(el).columnGap) || 0
  const parts = [...el.children] as HTMLElement[]
  return parts.reduce((acc, p) => acc + contentWidth(p), 0) + gap * (parts.length - 1) + 8
}

/** Меряет обе раскладки — для этого каждую надо на кадр показать. */
async function measure() {
  const el = hdrIn.value
  if (!el) return
  compact.value = false
  tight.value = false
  await nextTick()
  needNormal = rowWidth(el)
  tight.value = true
  await nextTick()
  needTight = rowWidth(el)
  apply()
}

function apply() {
  const el = hdrIn.value
  if (!el || !needNormal) return
  const space = available(el)
  compact.value = space < needTight
  tight.value = !compact.value && space < needNormal
}

let observer: ResizeObserver | null = null

onMounted(() => {
  measure()
  // Веб-шрифты приезжают позже и меняют ширину текста — пересчитываем после них.
  document.fonts?.ready.then(measure)
  observer = new ResizeObserver(apply)
  if (hdrIn.value) observer.observe(hdrIn.value)
})
// Смена языка меняет и длину пунктов, и их количество.
watch(navItems, () => nextTick(measure))

watch(open, (v) => {
  if (import.meta.client) document.body.classList.toggle('menu-open', v)
})
onUnmounted(() => {
  observer?.disconnect()
  if (import.meta.client) document.body.classList.remove('menu-open')
})
</script>

<template>
  <header id="hdr" class="hdr" :class="{ 'hdr--compact': compact, 'hdr--tight': tight }">
    <div ref="hdrIn" class="wrap hdr-in">
      <NuxtLink :to="localePath('/')" class="brand" @click="open = false">
        <svg class="brand-mark" viewBox="0 0 100 100" fill="none" aria-hidden="true">
          <rect width="100" height="100" rx="24" fill="#0B2E22" />
          <path d="M50 16 L84 50 L50 84 L16 50 Z" stroke="#C9A227" stroke-width="3" />
          <path d="M50 30 L70 50 L50 70 L30 50 Z" stroke="#E4C56A" stroke-width="2.4" />
          <circle cx="50" cy="50" r="6" fill="#C9A227" />
        </svg>
        <span class="brand-txt">
          <b>{{ t('brand.name') }}</b>
          <span>{{ t('brand.sub') }}</span>
        </span>
      </NuxtLink>

      <nav class="nav">
        <template v-for="item in navItems" :key="item.id">
          <NuxtLink v-if="isPage(item.extra.href)" :to="localePath(item.extra.href)">
            {{ item.title }}
          </NuxtLink>
          <a v-else :href="linkTo(item.extra.href)">{{ item.title }}</a>
        </template>
      </nav>

      <div class="hdr-act">
        <LanguageSwitcher />
        <a :href="linkTo('#contacts')" class="btn btn--gold">{{ t('cta.consult') }}</a>
        <button class="burger" :aria-label="t('common.menu', 'Меню')" @click="open = !open">
          <span />
        </button>
      </div>
    </div>
  </header>

  <div class="mobile">
    <template v-for="item in navItems" :key="'m' + item.id">
      <NuxtLink
        v-if="isPage(item.extra.href)"
        :to="localePath(item.extra.href)"
        @click="open = false"
      >{{ item.title }}</NuxtLink>
      <a v-else :href="linkTo(item.extra.href)" @click="open = false">{{ item.title }}</a>
    </template>
    <a :href="linkTo('#contacts')" class="btn btn--gold" @click="open = false">{{ t('cta.consult') }}</a>
    <LanguageSwitcher />
  </div>
</template>
