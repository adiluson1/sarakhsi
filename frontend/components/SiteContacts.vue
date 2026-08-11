<script setup lang="ts">
const { t, list, href, value } = useSite()
const cards = computed(() => list('contact_card'))
const mapEmbed = computed(() => t('contacts.map_embed'))
</script>

<template>
  <section id="contacts" class="sec">
    <div class="wrap">
      <div class="head-row">
        <div>
          <span class="eyebrow">{{ t('contacts.eyebrow') }}</span>
          <h2 class="rv nl">{{ t('contacts.title') }}</h2>
        </div>
        <p class="lead rv" data-d="1">{{ t('contacts.lead') }}</p>
      </div>

      <div class="contact-grid">
        <ContactForm />

        <div class="contact-side">
          <component
            :is="href(c.extra) !== '#' ? 'a' : 'div'"
            v-for="(c, i) in cards"
            :key="c.id"
            class="c-card rv"
            :data-d="i + 1"
            :href="href(c.extra) !== '#' ? href(c.extra) : undefined"
          >
            <div class="ci"><SiteIcon :name="c.extra.icon" :size="21" /></div>
            <div>
              <b>{{ c.title }}</b>
              <span>{{ value(c.extra) }}</span>
            </div>
          </component>

          <div class="map rv" data-d="4">
            <iframe
              v-if="mapEmbed"
              :src="mapEmbed"
              loading="lazy"
              referrerpolicy="no-referrer-when-downgrade"
              style="border: 0; width: 100%; height: 100%; min-height: 230px"
              :title="t('contacts.eyebrow')"
            />
            <template v-else>
              <div class="girih" />
              <div class="pin">
                <SiteIcon name="pin" :size="34" />
                {{ t('contacts.map_note') }}<br>
                <span style="opacity: 0.6">{{ t('contacts.map_hint') }}</span>
              </div>
            </template>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>
