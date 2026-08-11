<script setup lang="ts">
const { t, site } = useSite()
const items = computed(() => site.value.testimonials)
const index = ref(0)
const current = computed(() => items.value[index.value])
const fade = ref(true)

let timer: ReturnType<typeof setInterval> | null = null

function show(i: number) {
  if (i === index.value) return
  fade.value = false
  setTimeout(() => {
    index.value = i
    fade.value = true
  }, 220)
}
function next() {
  if (items.value.length) show((index.value + 1) % items.value.length)
}
function restart() {
  if (timer) clearInterval(timer)
  timer = setInterval(next, 7000)
}

onMounted(restart)
onUnmounted(() => timer && clearInterval(timer))
</script>

<template>
  <section v-if="items.length" class="sec sec--sand">
    <div class="wrap">
      <span class="eyebrow">{{ t('testimonials.eyebrow') }}</span>
      <div class="quote-main rv">
        <blockquote :style="{ opacity: fade ? 1 : 0, transition: 'opacity .45s' }">
          {{ current?.text }}
        </blockquote>
        <div class="quote-who" :style="{ opacity: fade ? 1 : 0, transition: 'opacity .45s' }">
          <div class="quote-av">{{ current?.initials }}</div>
          <div>
            <b>{{ current?.author_name }}</b>
            <span>{{ current?.author_role }}</span>
          </div>
        </div>
        <div v-if="items.length > 1" class="quote-dots">
          <button
            v-for="(q, i) in items"
            :key="q.id"
            :class="{ on: i === index }"
            :aria-label="`${i + 1}`"
            @click="show(i); restart()"
          />
        </div>
      </div>
    </div>
  </section>
</template>
