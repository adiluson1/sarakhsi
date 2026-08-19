<script setup lang="ts">
/** Список выпусков: слушаются прямо здесь, файл можно скачать. */
import type { Podcast } from '~/types'

defineProps<{ items: Podcast[] }>()

const { t } = useSite()
const { duration, formatDate } = useMediaFormat()

function meta(p: Podcast): string {
  return [formatDate(p.published_at), duration(p.duration_seconds)].filter(Boolean).join(' · ')
}

/** Имя скачиваемого файла: слаг выпуска с настоящим расширением аудио. */
function fileName(p: Podcast): string {
  const ext = (p.audio_path || '').split('.').pop() || 'mp3'
  return `${p.slug}.${ext}`
}
</script>

<template>
  <section id="podcasts" class="sec">
    <div class="wrap">
      <p v-if="!items.length" class="state">{{ t('podcasts.empty') }}</p>

      <div v-else class="pod-list">
        <article
          v-for="(p, i) in items"
          :key="p.id"
          class="pod rv"
          :data-d="Math.min(i, 6) || undefined"
        >
          <div class="pod-cover">
            <img v-if="p.cover_image" :src="mediaUrl(p.cover_image)" :alt="p.title" loading="lazy">
            <template v-else>
              <div class="girih" />
              <SiteIcon name="mic" :size="34" />
            </template>
          </div>

          <div class="pod-b">
            <span v-if="p.episode" class="pod-ep">{{ t('podcasts.episode') }} {{ p.episode }}</span>
            <h4>{{ p.title }}</h4>
            <p v-if="p.speaker" class="pod-speaker">{{ p.speaker }}</p>
            <p v-if="p.description" class="pod-text">{{ p.description }}</p>

            <!-- preload="none": страница с десятком выпусков не должна тянуть всё аудио сразу. -->
            <audio
              v-if="p.audio_path"
              class="pod-audio"
              controls
              preload="none"
              :src="mediaUrl(p.audio_path)"
            />

            <div class="pod-foot">
              <span v-if="meta(p)">{{ meta(p) }}</span>
              <a
                v-if="p.audio_path"
                class="link-arrow"
                :href="mediaUrl(p.audio_path)"
                :download="fileName(p)"
              >
                <SiteIcon name="download" :size="15" />
                {{ t('podcasts.download') }}
              </a>
            </div>
          </div>
        </article>
      </div>
    </div>
  </section>
</template>
