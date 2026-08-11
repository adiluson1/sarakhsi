<script setup lang="ts">
import type { NuxtError } from '#app'

defineProps<{ error: NuxtError }>()
const localePath = useLocalePath()
const { t } = useSite()
</script>

<template>
  <div>
    <AppHeader />
    <section class="sec" style="padding-top: 160px; text-align: center">
      <div class="wrap">
        <span class="eyebrow" style="justify-content: center">{{ error.statusCode }}</span>
        <h1 style="margin-bottom: 16px">{{ $t('common.notFoundTitle') }}</h1>
        <p class="lead" style="margin: 0 auto 30px">{{ $t('common.notFoundText') }}</p>
        <NuxtLink :to="localePath('/')" class="btn btn--dark" @click="clearError()">
          {{ $t('common.toHome') }}
          <SiteIcon name="arrow" :size="17" />
        </NuxtLink>
      </div>
    </section>
    <AppFooter />
  </div>
</template>
