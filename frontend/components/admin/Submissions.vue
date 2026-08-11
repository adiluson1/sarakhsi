<script setup lang="ts">
interface Submission {
  id: number
  name: string
  phone: string
  email: string | null
  topic: string | null
  message: string | null
  created_at: string
  is_processed: boolean
}

const { call } = useAdmin()
const items = ref<Submission[]>([])
const loading = ref(true)
const onlyNew = ref(false)

const visible = computed(() => (onlyNew.value ? items.value.filter((i) => !i.is_processed) : items.value))
const pending = computed(() => items.value.filter((i) => !i.is_processed).length)

async function load() {
  items.value = await call<Submission[]>('/contact-submissions')
  loading.value = false
}

async function toggle(item: Submission) {
  const value = !item.is_processed
  await call(`/contact-submissions/${item.id}/processed?value=${value}`, { method: 'PATCH' })
  item.is_processed = value
}

function when(iso: string): string {
  return new Date(iso).toLocaleString('ru-RU', { dateStyle: 'short', timeStyle: 'short' })
}

onMounted(load)
</script>

<template>
  <div>
    <div class="adm-head">
      <h2>Заявки с сайта</h2>
      <span class="note">{{ items.length }} всего · {{ pending }} необработанных</span>
    </div>

    <div class="adm-bar">
      <label class="adm-check" style="padding:0">
        <input v-model="onlyNew" type="checkbox"> только необработанные
      </label>
      <button class="adm-btn adm-btn--ghost" @click="load()">Обновить</button>
    </div>

    <div class="adm-card">
      <p v-if="loading" class="adm-empty">Загрузка…</p>
      <p v-else-if="!visible.length" class="adm-empty">Заявок нет</p>
      <table v-else class="adm-table">
        <thead>
          <tr>
            <th style="width:130px">Когда</th>
            <th style="width:180px">Кто</th>
            <th style="width:190px">Связь</th>
            <th>Задача</th>
            <th style="width:130px" />
          </tr>
        </thead>
        <tbody>
          <tr v-for="item in visible" :key="item.id" :class="{ done: item.is_processed }">
            <td>{{ when(item.created_at) }}</td>
            <td>
              {{ item.name }}
              <span v-if="item.topic" style="display:block;font-size:12px;color:var(--adm-muted)">
                {{ item.topic }}
              </span>
            </td>
            <td>
              <a :href="`tel:${item.phone}`">{{ item.phone }}</a>
              <a v-if="item.email" :href="`mailto:${item.email}`" style="display:block;font-size:13px">
                {{ item.email }}
              </a>
            </td>
            <td style="white-space:pre-wrap">{{ item.message }}</td>
            <td>
              <button class="adm-btn adm-btn--ghost" @click="toggle(item)">
                {{ item.is_processed ? 'Вернуть в работу' : 'Обработана' }}
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
