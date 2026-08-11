<script setup lang="ts">
/** Одиночные строки сайта: заголовки секций, подписи кнопок, контакты, SEO.
 *  Их много и они короткие, поэтому правим прямо в списке: изменил — ушёл с
 *  поля — сохранилось (PATCH по ключу, остальные языки не трогаются). */

interface Setting {
  id: number
  key: string
  group: string
  order: number
  kind: string
  note: string | null
  [lang: string]: any
}

const { call } = useAdmin()
const langs = useAdminLangs()

const items = ref<Setting[]>([])
const lang = ref('ru')
const search = ref('')
const group = ref('')
const loading = ref(true)
const status = reactive<Record<string, string>>({})
const adding = ref(false)
const draft = reactive({ key: '', group: 'general', kind: 'text', note: '' })

const field = computed(() => `value_${lang.value}`)

const groups = computed(() => [...new Set(items.value.map((i) => i.group))].sort())

const visible = computed(() => {
  const q = search.value.trim().toLowerCase()
  return items.value.filter((i) => {
    if (group.value && i.group !== group.value) return false
    if (!q) return true
    return i.key.toLowerCase().includes(q)
      || String(i.value_ru ?? '').toLowerCase().includes(q)
      || String(i[field.value] ?? '').toLowerCase().includes(q)
  })
})

/** Сколько строк ещё без перевода на текущем языке. */
const untranslated = computed(
  () => items.value.filter((i) => i.value_ru && !i[field.value]).length,
)

async function load() {
  items.value = await call<Setting[]>('/settings')
  loading.value = false
}

async function commit(item: Setting) {
  const value = item[field.value] ?? ''
  if (value === item.__saved) return
  status[item.key] = '…'
  try {
    await call(`/settings/by-key/${encodeURIComponent(item.key)}`, {
      method: 'PATCH',
      body: { [field.value]: value },
    })
    item.__saved = value
    status[item.key] = '✓'
    setTimeout(() => { if (status[item.key] === '✓') status[item.key] = '' }, 1800)
  } catch (e: any) {
    status[item.key] = 'ошибка: ' + (e?.data?.detail || e.message)
  }
}

function remember(item: Setting) {
  item.__saved = item[field.value] ?? ''
}

async function create() {
  if (!draft.key.trim()) return
  await call('/settings', {
    method: 'POST',
    body: { ...draft, order: 0, value_ru: '', value_en: null, value_ar: null, value_ky: null },
  })
  Object.assign(draft, { key: '', group: 'general', kind: 'text', note: '' })
  adding.value = false
  await load()
}

const removing = ref<number | null>(null)
async function remove(item: Setting) {
  await call(`/settings/${item.id}`, { method: 'DELETE' })
  removing.value = null
  await load()
}

onMounted(load)
</script>

<template>
  <div>
    <div class="adm-head">
      <h2>Строки сайта</h2>
      <span class="note">
        {{ items.length }} строк · без перевода на {{ lang.toUpperCase() }}: {{ untranslated }}
      </span>
    </div>

    <div class="adm-bar">
      <div class="adm-tabs" style="margin:0">
        <button
          v-for="l in langs" :key="l.code"
          :class="{ on: lang === l.code }"
          @click="lang = l.code"
        >{{ l.code.toUpperCase() }}</button>
      </div>
      <input v-model="search" class="adm-input" type="search" placeholder="Поиск по ключу или тексту">
      <select v-model="group" class="adm-select">
        <option value="">Все группы</option>
        <option v-for="g in groups" :key="g" :value="g">{{ g }}</option>
      </select>
      <button class="adm-btn adm-btn--ghost" @click="adding = !adding">
        {{ adding ? 'Свернуть' : 'Добавить строку' }}
      </button>
    </div>

    <div v-if="adding" class="adm-card adm-form" style="margin-bottom:16px">
      <div class="adm-row">
        <div class="adm-field">
          <label>Ключ *</label>
          <input v-model="draft.key" class="adm-input" placeholder="hero.badge">
        </div>
        <div class="adm-field">
          <label>Группа</label>
          <input v-model="draft.group" class="adm-input">
        </div>
        <div class="adm-field">
          <label>Тип</label>
          <select v-model="draft.kind" class="adm-select">
            <option value="text">строка</option>
            <option value="textarea">абзац</option>
            <option value="url">ссылка</option>
            <option value="raw">разметка</option>
          </select>
        </div>
        <div class="adm-field">
          <label>Пояснение</label>
          <input v-model="draft.note" class="adm-input">
        </div>
      </div>
      <div>
        <button class="adm-btn adm-btn--primary" :disabled="!draft.key.trim()" @click="create()">
          Создать
        </button>
      </div>
    </div>

    <div class="adm-card">
      <p v-if="loading" class="adm-empty">Загрузка…</p>
      <p v-else-if="!visible.length" class="adm-empty">Ничего не найдено</p>
      <table v-else class="adm-table">
        <thead>
          <tr>
            <th style="width:270px">Ключ</th>
            <th>Значение · {{ lang.toUpperCase() }}</th>
            <th style="width:110px" />
          </tr>
        </thead>
        <tbody>
          <tr v-for="item in visible" :key="item.id">
            <td>
              <code style="font-size:12.5px">{{ item.key }}</code>
              <span class="meta" style="display:block;font-size:12px;color:var(--adm-muted)">
                {{ item.note || item.group }}
              </span>
            </td>
            <td>
              <textarea
                v-if="item.kind === 'textarea' || item.kind === 'raw'"
                v-model="item[field]" class="adm-area" rows="3"
                :dir="lang === 'ar' ? 'rtl' : undefined"
                @focus="remember(item)" @blur="commit(item)"
              />
              <input
                v-else
                v-model="item[field]" class="adm-input" type="text"
                :dir="lang === 'ar' ? 'rtl' : undefined"
                @focus="remember(item)" @blur="commit(item)"
              >
              <span v-if="lang !== 'ru' && item.value_ru && !item[field]" class="hint"
                    style="font-size:12px;color:var(--adm-muted)">
                по-русски: {{ item.value_ru }}
              </span>
            </td>
            <td>
              <span class="adm-msg" :class="status[item.key]?.startsWith('ошибка') ? 'bad' : 'ok'">
                {{ status[item.key] }}
              </span>
              <button
                v-if="removing === item.id"
                class="adm-btn adm-btn--danger" @click="remove(item)"
              >Точно?</button>
              <button
                v-else class="adm-btn adm-btn--ghost" @click="removing = item.id"
              >Удалить</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
