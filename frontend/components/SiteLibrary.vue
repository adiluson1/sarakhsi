<script setup lang="ts">
/** Сетка книг: карточка с обложкой, аннотацией и прямой ссылкой на файл. */
import type { Book } from '~/types'

defineProps<{ items: Book[] }>()

const { t } = useSite()
const { fileSize } = useMediaFormat()

/** Строка под названием: год · 240 с. · PDF, 12,4 МБ */
function meta(b: Book): string {
  const parts: string[] = []
  if (b.year) parts.push(String(b.year))
  if (b.pages) parts.push(`${b.pages} ${t('library.pages')}`)
  const file = [b.file_format, fileSize(b.file_size)].filter(Boolean).join(', ')
  if (file) parts.push(file)
  return parts.join(' · ')
}
</script>

<template>
  <section id="library" class="sec">
    <div class="wrap">
      <p v-if="!items.length" class="state">{{ t('library.empty') }}</p>

      <div v-else class="lib-grid">
        <article
          v-for="(b, i) in items"
          :key="b.id"
          class="lib rv"
          :data-d="Math.min(i, 6) || undefined"
        >
          <div class="lib-cover">
            <img v-if="b.cover_image" :src="mediaUrl(b.cover_image)" :alt="b.title" loading="lazy">
            <template v-else>
              <div class="girih" />
              <SiteIcon name="book" :size="46" />
            </template>
            <span v-if="b.category" class="cat">{{ b.category }}</span>
          </div>

          <div class="lib-b">
            <h4>{{ b.title }}</h4>
            <p v-if="b.author" class="lib-author">{{ b.author }}</p>
            <p v-if="b.description" class="lib-text">{{ b.description }}</p>
            <span v-if="meta(b)" class="lib-meta">{{ meta(b) }}</span>
            <a
              v-if="b.file_path"
              class="btn btn--gold lib-dl"
              :href="mediaUrl(b.file_path)"
              :download="`${b.slug}.${(b.file_format || 'pdf').toLowerCase()}`"
            >
              <SiteIcon name="download" :size="16" />
              {{ t('library.download') }}
            </a>
          </div>
        </article>
      </div>
    </div>
  </section>
</template>
