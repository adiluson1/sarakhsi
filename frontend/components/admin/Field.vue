<script setup lang="ts">
import type { FieldSpec } from '~/composables/useAdmin'

const props = defineProps<{
  spec: FieldSpec
  model: Record<string, any>
  /** Язык, на котором сейчас правим переводимые поля. */
  lang: string
  rtl?: boolean
}>()

const name = computed(() => langField(props.spec, props.lang))
const value = computed({
  get: () => props.model[name.value],
  set: (v) => { props.model[name.value] = v },
})

/* JSON правится текстом: показываем ошибку разбора, но не теряем введённое. */
const raw = ref('')
const jsonError = ref('')
watch(
  () => [props.spec.type, props.model, name.value],
  () => {
    if (props.spec.type === 'json') raw.value = JSON.stringify(props.model[name.value] ?? {}, null, 2)
  },
  { immediate: true, deep: false },
)
function onJson(text: string) {
  raw.value = text
  try {
    props.model[name.value] = text.trim() ? JSON.parse(text) : {}
    jsonError.value = ''
  } catch (e: any) {
    jsonError.value = 'Не разбирается как JSON: ' + e.message
  }
}

/* input[type=datetime-local] работает с локальным временем без зоны. */
const asLocal = computed({
  get: () => (value.value ? String(value.value).slice(0, 16) : ''),
  set: (v: string) => { value.value = v ? new Date(v).toISOString() : null },
})

const rows = computed(() => (props.spec.type === 'markdown' ? 18 : 4))

/* Файлы книг и подкастов грузятся сразу: сервер кладёт их в хранилище и
   возвращает путь, который и сохраняется в записи. Старый файл удаляется
   на сервере при сохранении, когда путь поменялся. */
const { call } = useAdmin()
const uploading = ref(false)
const uploadError = ref('')

/** Человеческий размер: «12,4 МБ». */
function humanSize(bytes: number | null | undefined): string {
  if (!bytes) return ''
  const mb = bytes / (1024 * 1024)
  return mb < 1 ? `${Math.round(bytes / 1024)} КБ` : `${mb.toFixed(mb < 10 ? 1 : 0)} МБ`
}

const fileSize = computed(() =>
  props.spec.sizeKey ? humanSize(props.model[props.spec.sizeKey]) : '',
)

async function upload(event: Event) {
  const input = event.target as HTMLInputElement
  const file = input.files?.[0]
  if (!file) return
  uploading.value = true
  uploadError.value = ''
  try {
    const form = new FormData()
    form.append('file', file)
    const res = await call<{ path: string; size: number; name: string }>(
      `/media?kind=${props.spec.kind || 'cover'}`,
      { method: 'POST', body: form },
    )
    props.model[name.value] = res.path
    if (props.spec.sizeKey) props.model[props.spec.sizeKey] = res.size
  } catch (e: any) {
    uploadError.value = e?.data?.detail || e.message || 'Не загрузилось'
  } finally {
    uploading.value = false
    // Один и тот же файл должен выбираться повторно — иначе change не сработает.
    input.value = ''
  }
}

/** Что предлагать в диалоге выбора файла — совпадает с проверкой на сервере. */
const ACCEPT: Record<string, string> = {
  book: '.pdf,.epub,.doc,.docx',
  podcast: '.mp3,.m4a,.ogg,.wav',
  cover: '.jpg,.jpeg,.png,.webp',
}

/** Убирает файл из записи. С диска он удалится при сохранении. */
function clearFile() {
  props.model[name.value] = ''
  if (props.spec.sizeKey) props.model[props.spec.sizeKey] = null
}
</script>

<template>
  <div class="adm-field" :class="{ 'adm-check': spec.type === 'bool' }">
    <template v-if="spec.type === 'bool'">
      <input :id="name" v-model="value" type="checkbox">
      <label :for="name" style="margin:0">{{ spec.label }}</label>
    </template>

    <template v-else>
      <label :for="name">
        {{ spec.label }}
        <template v-if="spec.i18n"> · {{ lang.toUpperCase() }}</template>
        <template v-if="spec.required"> *</template>
      </label>

      <input
        v-if="spec.type === 'text'"
        :id="name" v-model="value" class="adm-input" type="text"
        :dir="rtl ? 'rtl' : undefined"
      >
      <input
        v-else-if="spec.type === 'number'"
        :id="name" v-model.number="value" class="adm-input" type="number"
      >
      <input
        v-else-if="spec.type === 'date'"
        :id="name" v-model="asLocal" class="adm-input" type="datetime-local"
      >
      <textarea
        v-else-if="spec.type === 'json'"
        :id="name" class="adm-area code" :value="raw" @input="onJson(($event.target as HTMLTextAreaElement).value)"
      />
      <div v-else-if="spec.type === 'file'" class="adm-file">
        <div v-if="value" class="adm-file-cur">
          <a :href="mediaUrl(String(value))" target="_blank" rel="noopener">
            {{ String(value).split('/').pop() }}
          </a>
          <span v-if="fileSize" class="size">{{ fileSize }}</span>
          <button type="button" class="adm-btn adm-btn--ghost" @click="clearFile()">Убрать</button>
        </div>
        <input
          :id="name" type="file" :accept="ACCEPT[spec.kind || 'cover']"
          :disabled="uploading" @change="upload($event)"
        >
        <p v-if="uploading" class="hint">Загружаем… большой файл может идти пару минут.</p>
      </div>

      <textarea
        v-else
        :id="name" v-model="value" class="adm-area" :class="{ code: spec.type === 'markdown' }"
        :rows="rows" :dir="rtl ? 'rtl' : undefined"
      />

      <p v-if="jsonError" class="err">{{ jsonError }}</p>
      <p v-else-if="uploadError" class="err">{{ uploadError }}</p>
      <p v-else-if="spec.hint" class="hint">{{ spec.hint }}</p>
    </template>
  </div>
</template>
