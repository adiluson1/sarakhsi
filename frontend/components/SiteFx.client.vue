<script setup lang="ts">
/**
 * Поведение страницы из макета: прогресс скролла, липкий хедер,
 * появление блоков, счётчики в статистике, плавные якоря.
 * Только клиент — на SSR ничего не рендерит, кроме полоски прогресса.
 */
const route = useRoute()
const progress = ref(0)
let io: IntersectionObserver | null = null
let raf = 0

function onScroll() {
  const y = window.scrollY || document.documentElement.scrollTop
  document.getElementById('hdr')?.classList.toggle('stuck', y > 40)
  const h = document.documentElement.scrollHeight - window.innerHeight
  progress.value = h > 0 ? (y / h) * 100 : 0
  sweepCounters()
}

function runCounter(el: HTMLElement) {
  if (el.dataset.done) return
  el.dataset.done = '1'
  const to = parseFloat(el.dataset.count || '0')
  const sfx = el.dataset.suffix || ''
  const dur = 1500
  let t0 = 0
  const step = (ts: number) => {
    if (!t0) t0 = ts
    const p = Math.min((ts - t0) / dur, 1)
    el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))) + sfx
    if (p < 1) requestAnimationFrame(step)
  }
  requestAnimationFrame(step)
}

function sweepCounters() {
  document.querySelectorAll<HTMLElement>('[data-count]').forEach((el) => {
    if (el.dataset.done) return
    if (el.getBoundingClientRect().top < window.innerHeight * 0.88) runCounter(el)
  })
}

function observeReveals() {
  io?.disconnect()
  io = new IntersectionObserver(
    (entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          e.target.classList.add('in')
          io?.unobserve(e.target)
        }
      })
    },
    { threshold: 0.12, rootMargin: '0px 0px -60px 0px' },
  )
  document.querySelectorAll('.rv:not(.in)').forEach((el) => io?.observe(el))
}

function onAnchorClick(ev: MouseEvent) {
  const a = (ev.target as HTMLElement)?.closest?.('a[href*="#"]') as HTMLAnchorElement | null
  if (!a) return
  const url = new URL(a.href, location.href)
  if (url.pathname !== location.pathname || !url.hash || url.hash === '#') return
  const el = document.querySelector(url.hash)
  if (!el) return
  ev.preventDefault()
  const top = el.getBoundingClientRect().top + window.scrollY - (url.hash === '#top' ? 0 : 74)
  window.scrollTo({ top, behavior: 'smooth' })
  history.replaceState(null, '', url.hash)
}

function refresh() {
  raf = requestAnimationFrame(() => {
    observeReveals()
    sweepCounters()
  })
}

onMounted(() => {
  window.addEventListener('scroll', onScroll, { passive: true })
  window.addEventListener('resize', sweepCounters)
  document.addEventListener('click', onAnchorClick)
  refresh()
  onScroll()
})

onUnmounted(() => {
  window.removeEventListener('scroll', onScroll)
  window.removeEventListener('resize', sweepCounters)
  document.removeEventListener('click', onAnchorClick)
  io?.disconnect()
  cancelAnimationFrame(raf)
  document.body.classList.remove('menu-open')
})

/** Контент приходит асинхронно — пере-наблюдаем новые блоки. */
watch(() => route.fullPath, () => nextTick(refresh))
const { pending } = useSite()
watch(pending, () => nextTick(refresh))
</script>

<template>
  <div id="progress" :style="{ width: progress + '%' }" />
</template>
