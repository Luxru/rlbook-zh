<script setup lang="ts">
import { computed } from 'vue'
import katex from 'katex'

const props = defineProps<{
  tex: string
  display?: boolean
}>()

const html = computed(() => {
  try {
    return katex.renderToString(props.tex, {
      displayMode: !!props.display,
      throwOnError: false,
      strict: false,
      trust: true,
      output: 'html',
    })
  } catch {
    return props.tex
  }
})
</script>

<template>
  <div v-if="display" class="katex-block" v-html="html" />
  <span v-else class="katex-inline" v-html="html" />
</template>
