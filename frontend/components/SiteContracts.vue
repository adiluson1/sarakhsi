<script setup lang="ts">
const { t, list } = useSite()
const items = computed(() => list('contract'))
const active = ref('')

watchEffect(() => {
  if (!active.value && items.value.length) active.value = items.value[0].slug
})
</script>

<template>
  <section id="contracts" class="sec sec--sand">
    <div class="wrap">
      <div class="head-row">
        <div>
          <span class="eyebrow">{{ t('contracts.eyebrow') }}</span>
          <h2 class="rv nl">{{ t('contracts.title') }}</h2>
        </div>
        <p class="lead rv" data-d="1">{{ t('contracts.lead') }}</p>
      </div>

      <div class="tabs-nav rv">
        <button
          v-for="c in items"
          :key="c.id"
          :class="{ on: active === c.slug }"
          @click="active = c.slug"
        >
          {{ c.title }} <i>{{ c.extra.arabic }}</i>
        </button>
      </div>

      <!-- маркеры стрелок общие для всех схем -->
      <svg width="0" height="0" style="position: absolute" aria-hidden="true">
        <defs>
          <marker id="ar" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
            <path d="M0 0 L9 4.5 L0 9z" fill="#C9A227" />
          </marker>
          <marker id="ar2" markerWidth="9" markerHeight="9" refX="7" refY="4.5" orient="auto">
            <path d="M0 0 L9 4.5 L0 9z" fill="#1B7A57" />
          </marker>
        </defs>
      </svg>

      <div
        v-for="c in items"
        v-show="active === c.slug"
        :key="'p' + c.id"
        class="tab-panel"
        :class="{ on: active === c.slug }"
      >
        <div>
          <h3>{{ c.title }}</h3>
          <div class="tab-ar">{{ c.extra.arabic }}</div>
          <p>{{ c.text }}</p>
          <ul class="tab-facts">
            <li v-for="(f, i) in (c.extra.facts || [])" :key="i">
              <SiteIcon name="check" :size="17" />{{ f }}
            </li>
          </ul>
          <a href="#contacts" class="link-arrow">
            {{ c.extra.cta }}
            <SiteIcon name="arrow" :size="15" />
          </a>
        </div>

        <figure class="scheme">
          <!-- SVG-схема хранится в БД и правится через админку -->
          <div v-html="c.extra.scheme" />
          <figcaption>{{ c.extra.caption }}</figcaption>
        </figure>
      </div>
    </div>
  </section>
</template>
