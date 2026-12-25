<script setup lang="ts">
import { onMounted, onUnmounted, ref } from 'vue'
import { useData } from 'vitepress'

type PaperTheme = 'paper' | 'sepia' | 'dark'
const PREF_KEY = 'rlbook_zh_reader_prefs_v1'

const { isDark } = useData()
const open = ref(false)
const paperTheme = ref<PaperTheme>('paper')
const fontSize = ref<number>(17)
const scrollPct = ref<number>(0)

function applyPrefs() {
  const html = document.documentElement
  html.style.setProperty('--book-font-size', `${fontSize.value}px`)
  html.classList.remove('theme-sepia')
  if (paperTheme.value === 'dark') {
    isDark.value = true
  } else {
    isDark.value = false
    if (paperTheme.value === 'sepia') {
      html.classList.add('theme-sepia')
    }
  }
  try {
    localStorage.setItem(
      PREF_KEY,
      JSON.stringify({ paperTheme: paperTheme.value, fontSize: fontSize.value })
    )
  } catch {
    // ignore storage errors
  }
}

function setTheme(t: PaperTheme) {
  paperTheme.value = t
  applyPrefs()
}

function stepFont(delta: number) {
  fontSize.value = Math.max(14, Math.min(22, fontSize.value + delta))
  applyPrefs()
}

function resetFont() {
  fontSize.value = 17
  applyPrefs()
}

function updateScroll() {
  const doc = document.documentElement
  const max = doc.scrollHeight - doc.clientHeight
  scrollPct.value = max > 0 ? Math.min(100, Math.max(0, (doc.scrollTop / max) * 100)) : 0
}

function handleOutside(e: MouseEvent) {
  const target = e.target as HTMLElement | null
  if (open.value && target && !target.closest('.reader-toolbar-ui')) {
    open.value = false
  }
}

onMounted(() => {
  try {
    const raw = localStorage.getItem(PREF_KEY)
    if (raw) {
      const saved = JSON.parse(raw)
      if (saved.paperTheme === 'paper' || saved.paperTheme === 'sepia' || saved.paperTheme === 'dark') {
        paperTheme.value = saved.paperTheme
      }
      if (typeof saved.fontSize === 'number') {
        fontSize.value = Math.max(14, Math.min(22, saved.fontSize))
      }
    } else if (isDark.value) {
      paperTheme.value = 'dark'
    }
  } catch {
    // ignore
  }
  applyPrefs()
  updateScroll()
  window.addEventListener('scroll', updateScroll, { passive: true })
  document.addEventListener('click', handleOutside)
})

onUnmounted(() => {
  window.removeEventListener('scroll', updateScroll)
  document.removeEventListener('click', handleOutside)
})
</script>

<template>
  <div class="reader-progress-bar" :style="{ width: scrollPct + '%' }" aria-hidden="true" />
  <div class="reader-toolbar-ui">
    <button
      type="button"
      class="reader-fab"
      title="阅读外观与字号设置"
      @click.stop="open = !open"
    >
      Aa
    </button>

    <div v-if="open" class="reader-popover" @click.stop>
      <div class="reader-row">
        <span class="reader-label">纸张配色</span>
        <div class="reader-pills">
          <button
            type="button"
            class="reader-pill pill-paper"
            :class="{ active: paperTheme === 'paper' }"
            @click="setTheme('paper')"
          >
            纸白
          </button>
          <button
            type="button"
            class="reader-pill pill-sepia"
            :class="{ active: paperTheme === 'sepia' }"
            @click="setTheme('sepia')"
          >
            护眼
          </button>
          <button
            type="button"
            class="reader-pill pill-dark"
            :class="{ active: paperTheme === 'dark' }"
            @click="setTheme('dark')"
          >
            夜间
          </button>
        </div>
      </div>

      <div class="reader-row">
        <span class="reader-label">正文字号</span>
        <div class="reader-font-ctrl">
          <button type="button" class="reader-step-btn" @click="stepFont(-1)">A-</button>
          <button type="button" class="reader-size-val" title="恢复默认字号" @click="resetFont">
            {{ fontSize }}px
          </button>
          <button type="button" class="reader-step-btn" @click="stepFont(1)">A+</button>
        </div>
      </div>
    </div>
  </div>
</template>
