<script setup lang="ts">
/** Админка: всё содержимое сайта правится отсюда.
 *  Рендерится только в браузере — токен не должен попадать в SSR-разметку. */

definePageMeta({ layout: 'admin' })
defineI18nRoute(false)
useHead({ title: 'Админка · Сарахси Эдвайзори', meta: [{ name: 'robots', content: 'noindex' }] })

const { token, check, restore, remember, forget } = useAdmin()

const tabs = [
  { id: 'settings', name: 'Строки сайта' },
  { id: 'content', name: 'Блоки страницы' },
  { id: 'services', name: 'Услуги' },
  { id: 'articles', name: 'Статьи' },
  { id: 'books', name: 'Библиотека' },
  { id: 'podcasts', name: 'Подкасты' },
  { id: 'testimonials', name: 'Отзывы' },
  { id: 'submissions', name: 'Заявки' },
] as const

const tab = ref<(typeof tabs)[number]['id']>('settings')
const input = ref('')
const checking = ref(false)
const error = ref('')
const ready = ref(false)

onMounted(async () => {
  restore()
  if (token.value && !(await check(token.value))) forget()
  ready.value = true
})

async function submit() {
  checking.value = true
  error.value = ''
  if (await check(input.value.trim())) {
    remember(input.value.trim())
    input.value = ''
  } else {
    error.value = 'Токен не подошёл'
  }
  checking.value = false
}
</script>

<template>
  <ClientOnly>
    <div v-if="!ready" class="adm-login"><p>Загрузка…</p></div>

    <div v-else-if="!token" class="adm-login">
      <form class="adm-card" @submit.prevent="submit()">
        <h1>Админка сайта</h1>
        <p>Введите админ-токен — значение <code>ADMIN_TOKEN</code> из файла <code>.env</code>.</p>
        <input
          v-model="input" class="adm-input" type="password"
          placeholder="Админ-токен" autocomplete="current-password"
        >
        <button class="adm-btn adm-btn--primary" :disabled="checking || !input.trim()">
          {{ checking ? 'Проверяем…' : 'Войти' }}
        </button>
        <p v-if="error" class="adm-msg bad">{{ error }}</p>
      </form>
    </div>

    <div v-else class="adm-shell">
      <aside class="adm-side">
        <h1>Сарахси</h1>
        <div class="sub">управление сайтом</div>
        <button
          v-for="t in tabs" :key="t.id"
          :class="{ on: tab === t.id }" @click="tab = t.id"
        >{{ t.name }}</button>
        <span class="spacer" />
        <NuxtLink to="/" class="exit" style="padding:9px 12px">← Открыть сайт</NuxtLink>
        <button class="exit" @click="forget()">Выйти</button>
      </aside>

      <main class="adm-main">
        <AdminSettings v-if="tab === 'settings'" />
        <AdminCollection v-else-if="tab === 'content'" :spec="CONTENT_SPEC" />
        <AdminCollection v-else-if="tab === 'services'" :spec="SERVICES_SPEC" />
        <AdminCollection v-else-if="tab === 'articles'" :spec="ARTICLES_SPEC" />
        <AdminCollection v-else-if="tab === 'books'" :spec="BOOKS_SPEC" />
        <AdminCollection v-else-if="tab === 'podcasts'" :spec="PODCASTS_SPEC" />
        <AdminCollection v-else-if="tab === 'testimonials'" :spec="TESTIMONIALS_SPEC" />
        <AdminSubmissions v-else-if="tab === 'submissions'" />
      </main>
    </div>
  </ClientOnly>
</template>
