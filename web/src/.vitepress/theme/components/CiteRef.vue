<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref } from 'vue'
import { withBase } from 'vitepress'
import refsData from '../data/refs.json'

interface RefEntry {
  num: number
  key: string
  author: string
  title: string
  year: string
  venue: string
  formatted: string
}

const props = defineProps<{
  ids: number[]
  note?: string
}>()

const open = ref(false)
const rootEl = ref<HTMLElement | null>(null)

const entries = computed<RefEntry[]>(() => {
  const dict = refsData as Record<string, RefEntry>
  return props.ids.map((id) => dict[String(id)]).filter(Boolean)
})

const labelText = computed(() => {
  const base = props.ids.join(', ')
  return props.note ? `[${base}, ${props.note}]` : `[${base}]`
})

function toggle(e: MouseEvent) {
  e.preventDefault()
  e.stopPropagation()
  open.value = !open.value
}

function handleDocClick(e: MouseEvent) {
  if (open.value && rootEl.value && !rootEl.value.contains(e.target as Node)) {
    open.value = false
  }
}

onMounted(() => document.addEventListener('click', handleDocClick))
onUnmounted(() => document.removeEventListener('click', handleDocClick))
</script>

<template>
  <span ref="rootEl" class="cite-wrap">
    <button type="button" class="cite-btn" :title="'查看参考文献 ' + labelText" @click="toggle">
      {{ labelText }}
    </button>
    <span v-if="open" class="cite-popover" role="dialog" @click.stop>
      <span v-for="item in entries" :key="item.num" class="cite-pop-item">
        <span class="cite-pop-head">
          <strong>[{{ item.num }}]</strong>
          <a :href="withBase(`/references#ref-${item.num}`)" class="cite-pop-link" @click="open = false">
            转到参考文献 ↗
          </a>
        </span>
        <span class="cite-pop-body">{{ item.formatted }}</span>
      </span>
    </span>
  </span>
</template>
