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
      <textarea
        v-else
        :id="name" v-model="value" class="adm-area" :class="{ code: spec.type === 'markdown' }"
        :rows="rows" :dir="rtl ? 'rtl' : undefined"
      />

      <p v-if="jsonError" class="err">{{ jsonError }}</p>
      <p v-else-if="spec.hint" class="hint">{{ spec.hint }}</p>
    </template>
  </div>
</template>
