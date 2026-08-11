<script setup lang="ts">
const { t, list } = useSite()

const topics = computed(() => list('form_topic'))
const form = reactive({ name: '', phone: '', email: '', topic: '', message: '' })
const sent = ref(false)
const sending = ref(false)
const error = ref('')

watchEffect(() => {
  if (!form.topic && topics.value.length) form.topic = topics.value[0].title || ''
})

async function submit() {
  error.value = ''
  if (!form.name.trim() || !form.phone.trim()) {
    error.value = t('form.error_required')
    return
  }
  sending.value = true
  try {
    await apiPost('/contact', {
      name: form.name.trim(),
      phone: form.phone.trim(),
      email: form.email.trim() || null,
      topic: form.topic || null,
      message: form.message.trim() || null,
    })
    sent.value = true
  } catch {
    error.value = t('form.error_send')
  } finally {
    sending.value = false
  }
}
</script>

<template>
  <div class="form rv">
    <form v-if="!sent" novalidate @submit.prevent="submit">
      <div class="f-row">
        <div class="field">
          <label for="f-name">{{ t('form.name') }}</label>
          <input id="f-name" v-model="form.name" type="text" :placeholder="t('form.name_ph')" required>
        </div>
        <div class="field">
          <label for="f-phone">{{ t('form.phone') }}</label>
          <input id="f-phone" v-model="form.phone" type="tel" :placeholder="t('form.phone_ph')" required>
        </div>
      </div>

      <div class="field">
        <label for="f-email">{{ t('form.email') }}</label>
        <input id="f-email" v-model="form.email" type="email" :placeholder="t('form.email_ph')">
      </div>

      <div v-if="topics.length" class="field">
        <label for="f-topic">{{ t('form.topic') }}</label>
        <select id="f-topic" v-model="form.topic">
          <option v-for="o in topics" :key="o.id" :value="o.title || ''">{{ o.title }}</option>
        </select>
      </div>

      <div class="field">
        <label for="f-msg">{{ t('form.message') }}</label>
        <textarea id="f-msg" v-model="form.message" :placeholder="t('form.message_ph')" />
      </div>

      <button type="submit" class="btn btn--dark" :disabled="sending">
        {{ t('form.submit') }}
        <SiteIcon name="arrow" :size="17" />
      </button>

      <p v-if="error" class="note" style="color: #b3261e">{{ error }}</p>
      <p v-else class="note">{{ t('form.note') }}</p>
    </form>

    <div v-else class="form-ok on">
      <div class="ico"><SiteIcon name="check" :size="30" /></div>
      <h3>{{ t('form.success_title') }}</h3>
      <p>{{ t('form.success_text') }}</p>
    </div>
  </div>
</template>
