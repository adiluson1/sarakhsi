<script setup lang="ts">
/** Блок главной: короткие списки библиотеки и подкастов бок о бок.
 *  Данные приходят вместе с остальным содержимым главной (/api/site). */
import type { Book, Podcast } from '~/types'

const { t, site } = useSite()
const { fileSize, duration, formatDate } = useMediaFormat()
const localePath = useLocalePath()

const books = computed(() => site.value.books)
const episodes = computed(() => site.value.podcasts)

/** Подпись книги: PDF · 12,4 МБ · 240 с. */
function bookMeta(b: Book): string {
  return [b.file_format, fileSize(b.file_size), b.pages ? `${b.pages} ${t('library.pages')}` : '']
    .filter(Boolean)
    .join(' · ')
}

function episodeMeta(p: Podcast): string {
  return [formatDate(p.published_at), duration(p.duration_seconds)].filter(Boolean).join(' · ')
}

/** Имя скачиваемого файла: слаг с настоящим расширением. */
function fileName(slug: string, path: string | null, fallback: string): string {
  return `${slug}.${(path || '').split('.').pop() || fallback}`
}
</script>

<template>
  <!-- Пока не загружено ни одной книги и ни одного выпуска, блока на главной нет:
       две пустые колонки «скоро появятся» смотрелись бы недоделкой. -->
  <section v-if="books.length || episodes.length" id="materials" class="sec">
    <div class="wrap">
      <div class="head-row">
        <div>
          <span class="eyebrow">{{ t('materials.eyebrow') }}</span>
          <h2 class="rv nl">{{ t('materials.title') }}</h2>
        </div>
        <p class="lead rv" data-d="1">{{ t('materials.lead') }}</p>
      </div>

      <div class="mat-grid">
        <section v-if="books.length" class="mat rv">
          <header class="mat-top">
            <span class="mat-ico"><SiteIcon name="book" :size="19" /></span>
            <h3>{{ t('library.eyebrow') }}</h3>
            <NuxtLink :to="localePath('/library')" class="link-arrow">
              {{ t('library.cta_all') }}
              <SiteIcon name="arrow" :size="15" />
            </NuxtLink>
          </header>

          <ul class="mat-list">
            <li v-for="b in books" :key="b.id">
              <NuxtLink :to="localePath('/library')" class="mat-item">
                <span class="mat-thumb">
                  <img v-if="b.cover_image" :src="mediaUrl(b.cover_image)" :alt="b.title" loading="lazy">
                  <SiteIcon v-else name="book" :size="18" />
                </span>
                <span class="mat-txt">
                  <b>{{ b.title }}</b>
                  <span v-if="b.author" class="mat-sub">{{ b.author }}</span>
                  <span v-if="bookMeta(b)" class="mat-meta">{{ bookMeta(b) }}</span>
                </span>
              </NuxtLink>
              <a
                v-if="b.file_path"
                class="mat-act"
                :href="mediaUrl(b.file_path)"
                :download="fileName(b.slug, b.file_path, 'pdf')"
                :title="t('library.download')"
                :aria-label="`${t('library.download')}: ${b.title}`"
              ><SiteIcon name="download" :size="17" /></a>
            </li>
          </ul>
        </section>

        <section v-if="episodes.length" class="mat rv" data-d="1">
          <header class="mat-top">
            <span class="mat-ico"><SiteIcon name="mic" :size="19" /></span>
            <h3>{{ t('podcasts.eyebrow') }}</h3>
            <NuxtLink :to="localePath('/podcasts')" class="link-arrow">
              {{ t('podcasts.cta_all') }}
              <SiteIcon name="arrow" :size="15" />
            </NuxtLink>
          </header>

          <ul class="mat-list">
            <li v-for="p in episodes" :key="p.id">
              <NuxtLink :to="localePath('/podcasts')" class="mat-item">
                <span class="mat-thumb mat-thumb--round">
                  <img v-if="p.cover_image" :src="mediaUrl(p.cover_image)" :alt="p.title" loading="lazy">
                  <b v-else-if="p.episode">{{ p.episode }}</b>
                  <SiteIcon v-else name="mic" :size="18" />
                </span>
                <span class="mat-txt">
                  <b>{{ p.title }}</b>
                  <span v-if="p.speaker" class="mat-sub">{{ p.speaker }}</span>
                  <span v-if="episodeMeta(p)" class="mat-meta">{{ episodeMeta(p) }}</span>
                </span>
              </NuxtLink>
              <a
                v-if="p.audio_path"
                class="mat-act"
                :href="mediaUrl(p.audio_path)"
                :download="fileName(p.slug, p.audio_path, 'mp3')"
                :title="t('podcasts.download')"
                :aria-label="`${t('podcasts.download')}: ${p.title}`"
              ><SiteIcon name="download" :size="17" /></a>
            </li>
          </ul>
        </section>
      </div>
    </div>
  </section>
</template>
