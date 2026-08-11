<script setup lang="ts">
import type { CollectionSpec } from '~/composables/useAdmin'

const props = defineProps<{ spec: CollectionSpec }>()

const { call } = useAdmin()
const langs = useAdminLangs()

const items = ref<Record<string, any>[]>([])
const current = ref<Record<string, any> | null>(null)
const isNew = ref(false)
const lang = ref('ru')
const search = ref('')
const group = ref('')
const busy = ref(false)
const message = ref('')
const failed = ref(false)
const confirmDelete = ref(false)

const plain = computed(() => props.spec.fields.filter((f) => !f.i18n))
const translated = computed(() => props.spec.fields.filter((f) => f.i18n))

const groups = computed(() => {
  const key = props.spec.groupBy
  if (!key) return []
  return [...new Set(items.value.map((i) => String(i[key] ?? '')))].sort()
})

const visible = computed(() => {
  const q = search.value.trim().toLowerCase()
  return items.value.filter((i) => {
    if (group.value && String(i[props.spec.groupBy!] ?? '') !== group.value) return false
    if (!q) return true
    return Object.values(i).some((v) => typeof v === 'string' && v.toLowerCase().includes(q))
  })
})

function caption(item: Record<string, any>): string {
  return String(item[props.spec.label] ?? '') || `#${item.id}`
}

/** Языки, на которых заполнено не всё, помечаем точкой. */
function incomplete(code: string): boolean {
  const item = current.value
  if (!item) return false
  return translated.value.some((f) => {
    const ru = item[langField(f, 'ru')]
    return ru && !item[langField(f, code)]
  })
}

const loading = ref(true)

async function load(keepId?: number) {
  items.value = await call<Record<string, any>[]>(props.spec.endpoint)
  current.value = keepId ? items.value.find((i) => i.id === keepId) ?? null : null
  loading.value = false
}

function pick(item: Record<string, any>) {
  // Правим копию: отмена не должна менять список.
  current.value = JSON.parse(JSON.stringify(item))
  isNew.value = false
  confirmDelete.value = false
  message.value = ''
}

function blank() {
  const draft: Record<string, any> = {}
  for (const f of props.spec.fields) {
    const codes = f.i18n ? langs.value.map((l) => l.code) : ['ru']
    for (const code of codes) {
      const key = langField(f, code)
      draft[key] = f.type === 'bool' ? key === 'is_active'
        : f.type === 'number' ? 0
          : f.type === 'json' ? {}
            : f.type === 'date' ? null
              : ''
    }
  }
  if (props.spec.groupBy && group.value) draft[props.spec.groupBy] = group.value
  current.value = draft
  isNew.value = true
  confirmDelete.value = false
  message.value = ''
}

const missing = computed(() => {
  const item = current.value
  if (!item) return []
  return props.spec.fields
    .filter((f) => f.required && !String(item[langField(f, 'ru')] ?? '').trim())
    .map((f) => f.label)
})

async function save() {
  const item = current.value
  if (!item || missing.value.length) return
  busy.value = true
  failed.value = false
  try {
    const { id, ...payload } = item
    const saved = isNew.value
      ? await call<any>(props.spec.endpoint, { method: 'POST', body: payload })
      : await call<any>(`${props.spec.endpoint}/${id}`, { method: 'PUT', body: payload })
    await load(saved.id)
    pick(items.value.find((i) => i.id === saved.id)!)
    message.value = 'Сохранено'
  } catch (e: any) {
    failed.value = true
    message.value = 'Не сохранилось: ' + (e?.data?.detail || e.message)
  } finally {
    busy.value = false
  }
}

async function remove() {
  const item = current.value
  if (!item?.id) return
  busy.value = true
  try {
    await call(`${props.spec.endpoint}/${item.id}`, { method: 'DELETE' })
    await load()
    message.value = 'Удалено'
  } catch (e: any) {
    failed.value = true
    message.value = 'Не удалилось: ' + (e?.data?.detail || e.message)
  } finally {
    busy.value = false
    confirmDelete.value = false
  }
}

onMounted(load)
</script>

<template>
  <div>
    <div class="adm-head">
      <h2>{{ spec.title }}</h2>
      <span class="note">{{ items.length }} записей</span>
    </div>

    <div class="adm-bar">
      <input v-model="search" class="adm-input" type="search" placeholder="Поиск по тексту">
      <select v-if="spec.groupBy" v-model="group" class="adm-select">
        <option value="">Все секции</option>
        <option v-for="g in groups" :key="g" :value="g">{{ g }}</option>
      </select>
      <button class="adm-btn adm-btn--primary" @click="blank()">Добавить</button>
    </div>

    <div class="adm-split">
      <div class="adm-card adm-list">
        <button
          v-for="item in visible"
          :key="item.id"
          :class="{ on: current?.id === item.id, off: item.is_active === false || item.is_published === false }"
          @click="pick(item)"
        >
          {{ caption(item) }}
          <span v-if="spec.groupBy" class="meta">{{ item[spec.groupBy] }}</span>
        </button>
        <p v-if="loading" class="adm-empty">Загрузка…</p>
        <p v-else-if="!visible.length" class="adm-empty">Ничего не найдено</p>
      </div>

      <div v-if="current" class="adm-card">
        <div class="adm-form">
          <div class="adm-row">
            <AdminField
              v-for="f in plain" :key="f.key"
              :spec="f" :model="current" lang="ru"
            />
          </div>

          <div v-if="translated.length">
            <div class="adm-tabs">
              <button
                v-for="l in langs" :key="l.code"
                :class="{ on: lang === l.code, empty: incomplete(l.code) }"
                :title="incomplete(l.code) ? 'Есть незаполненные поля' : ''"
                @click="lang = l.code"
              >{{ l.code.toUpperCase() }}</button>
            </div>
            <div style="display:flex;flex-direction:column;gap:14px">
              <AdminField
                v-for="f in translated" :key="f.key + lang"
                :spec="f" :model="current" :lang="lang" :rtl="lang === 'ar'"
              />
            </div>
          </div>
        </div>

        <div class="adm-foot">
          <button class="adm-btn adm-btn--primary" :disabled="busy || !!missing.length" @click="save()">
            {{ isNew ? 'Создать' : 'Сохранить' }}
          </button>
          <button class="adm-btn adm-btn--ghost" @click="current = null">Отмена</button>
          <span v-if="missing.length" class="adm-msg bad">Заполните по-русски: {{ missing.join(', ') }}</span>
          <span v-else-if="message" class="adm-msg" :class="failed ? 'bad' : 'ok'">{{ message }}</span>
          <span class="spacer" />
          <button
            v-if="!isNew"
            class="adm-btn adm-btn--danger"
            @click="confirmDelete ? remove() : (confirmDelete = true)"
          >{{ confirmDelete ? 'Точно удалить?' : 'Удалить' }}</button>
        </div>
      </div>

      <div v-else class="adm-card adm-empty">Выберите запись слева или добавьте новую</div>
    </div>
  </div>
</template>
