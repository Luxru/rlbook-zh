<script setup lang="ts">
import { computed, nextTick, onMounted, onUnmounted, ref, watch } from 'vue'
import { useData, useRoute, useRouter, withBase } from 'vitepress'
import type HighlighterType from 'web-highlighter'
import type { DomMeta } from 'web-highlighter/dist/types'

type HighlightColor = 'yellow' | 'green' | 'blue' | 'pink'

interface BookAnnotationItem {
  id: string
  path: string
  pageTitle: string
  startMeta: DomMeta
  endMeta: DomMeta
  text: string
  color: HighlightColor
  note: string
  createdAt: string
  updatedAt: string
}

const STORAGE_KEY = 'rlbook_zh_annotations_v1'
const COLORS: Array<{ key: HighlightColor; label: string; swatch: string }> = [
  { key: 'yellow', label: '重点黄', swatch: '#fde047' },
  { key: 'green', label: '算法绿', swatch: '#86efac' },
  { key: 'blue', label: '概念蓝', swatch: '#93c5fd' },
  { key: 'pink', label: '疑问粉', swatch: '#f9a8d4' },
]

const route = useRoute()
const router = useRouter()
const { page, site } = useData()

let HighlighterCtor: typeof HighlighterType | null = null
let highlighter: HighlighterType | null = null
let selectionTimer: ReturnType<typeof setTimeout> | null = null
let pendingRange: Range | null = null
let pendingJumpId: string | null = null

const annotations = ref<BookAnnotationItem[]>([])
const drawerOpen = ref(false)
const drawerScope = ref<'page' | 'all'>('page')
const filterColor = ref<HighlightColor | 'all'>('all')
const searchQuery = ref('')
const toastMsg = ref('')
let toastTimer: ReturnType<typeof setTimeout> | null = null

// Selection floating bar state
const selMenu = ref({
  visible: false,
  top: 0,
  left: 0,
  text: '',
})

// Active highlight inspector popover state
const inspector = ref<{
  visible: boolean
  id: string
  top: number
  left: number
  noteDraft: string
}>({
  visible: false,
  id: '',
  top: 0,
  left: 0,
  noteDraft: '',
})

const fileInputRef = ref<HTMLInputElement | null>(null)
const noteInputRef = ref<HTMLTextAreaElement | null>(null)

function normalizePath(rawPath: string): string {
  const base = site.value.base || '/'
  let p = rawPath
  if (base !== '/' && p.startsWith(base)) {
    p = '/' + p.slice(base.length)
  }
  p = p.split('#')[0].split('?')[0]
  p = p.replace(/\.html$/, '').replace(/\/index$/, '/')
  if (!p.startsWith('/')) p = '/' + p
  return p || '/'
}

const currentPath = computed(() => normalizePath(route.path))
const currentTitle = computed(() => page.value.title || '强化学习的数学原理')

const pageAnnotations = computed(() =>
  annotations.value.filter((a) => a.path === currentPath.value)
)

const filteredAnnotations = computed(() => {
  const list = drawerScope.value === 'page' ? pageAnnotations.value : annotations.value
  const q = searchQuery.value.trim().toLowerCase()
  return list
    .filter((a) => filterColor.value === 'all' || a.color === filterColor.value)
    .filter(
      (a) =>
        !q ||
        a.text.toLowerCase().includes(q) ||
        a.note.toLowerCase().includes(q) ||
        a.pageTitle.toLowerCase().includes(q)
    )
    .slice()
    .sort((a, b) => b.updatedAt.localeCompare(a.updatedAt))
})

const activeAnnotation = computed(() =>
  annotations.value.find((a) => a.id === inspector.value.id) || null
)

function showToast(msg: string) {
  toastMsg.value = msg
  if (toastTimer) clearTimeout(toastTimer)
  toastTimer = setTimeout(() => {
    toastMsg.value = ''
  }, 2600)
}

function loadFromStorage() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    if (raw) {
      const parsed = JSON.parse(raw)
      if (Array.isArray(parsed)) {
        annotations.value = parsed
      }
    }
  } catch {
    annotations.value = []
  }
}

function saveToStorage() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(annotations.value))
  } catch {
    showToast('本地存储空间不足，请先导出备份')
  }
}

function colorClasses(color: HighlightColor, hasNote: boolean): string[] {
  const cls = [`book-hl`, `hl-${color}`]
  if (hasNote) cls.push('hl-has-note')
  return cls
}

function applyClassesForItem(item: BookAnnotationItem) {
  if (!highlighter) return
  for (const c of COLORS) {
    highlighter.removeClass(`hl-${c.key}`, item.id)
  }
  highlighter.removeClass('hl-has-note', item.id)
  highlighter.addClass(`hl-${item.color}`, item.id)
  if (item.note.trim()) {
    highlighter.addClass('hl-has-note', item.id)
  }
}

function getContentRoot(): HTMLElement | null {
  return document.querySelector('.vp-doc') as HTMLElement | null
}

function disposeHighlighter() {
  if (highlighter) {
    try {
      highlighter.dispose()
    } catch {
      // ignore dispose errors on unmounted nodes
    }
    highlighter = null
  }
}

async function initPageHighlighter() {
  disposeHighlighter()
  selMenu.value.visible = false
  inspector.value.visible = false

  await nextTick()
  const root = getContentRoot()
  if (!root) return

  if (!HighlighterCtor) {
    const mod = await import('web-highlighter')
    HighlighterCtor = mod.default
  }

  highlighter = new HighlighterCtor({
    $root: root,
    wrapTag: 'mark',
    exceptSelectors: [
      '.katex',
      '.katex-inline',
      '.katex-block',
      '.katex-display',
      'mjx-container',
      'svg',
      'button',
      'input',
      'textarea',
      '.cite-wrap',
      '.cite-popover',
      '.proof-toggle',
      '.qa-toggle',
      '.header-anchor',
      '.book-lightbox',
    ],
    style: {
      className: ['book-hl'],
    },
  })

  // Keep auto-highlight OFF so casual text selection shows our popover instead of highlighting immediately
  highlighter.stop()

  // Handle clicking/tapping an existing highlight
  highlighter.on(HighlighterCtor.event.CLICK, ({ id }, _h, ev) => {
    const item = annotations.value.find((a) => a.id === id)
    if (!item) return
    selMenu.value.visible = false
    const doms = highlighter?.getDoms(id) || []
    const targetRect =
      doms[0]?.getBoundingClientRect() ||
      (ev && 'clientX' in ev
        ? new DOMRect(ev.clientX, ev.clientY, 1, 1)
        : new DOMRect(window.innerWidth / 2, 160, 1, 1))
    openInspector(item, targetRect)
  })

  // Restore saved annotations for current page
  const pageItems = annotations.value.filter((a) => a.path === currentPath.value)
  for (const item of pageItems) {
    try {
      highlighter.fromStore(item.startMeta, item.endMeta, item.text, item.id)
      applyClassesForItem(item)
    } catch {
      // Ignore stale anchors if DOM changed
    }
  }

  // If we navigated here from the annotation drawer, scroll to the target highlight
  if (pendingJumpId) {
    const jumpId = pendingJumpId
    pendingJumpId = null
    setTimeout(() => scrollToHighlight(jumpId), 120)
  }
}

function clampPopoverPosition(rect: DOMRect, popWidth: number, popHeight: number) {
  const vw = window.innerWidth
  const vh = window.innerHeight
  const margin = 12
  let left = rect.left + rect.width / 2 - popWidth / 2
  left = Math.max(margin, Math.min(vw - popWidth - margin, left))
  let top = rect.top - popHeight - 10
  if (top < 64) {
    top = Math.min(vh - popHeight - margin, rect.bottom + 10)
  }
  return { top: Math.max(margin, top), left }
}

function handleSelectionCheck() {
  const sel = window.getSelection()
  if (!sel || sel.isCollapsed || sel.rangeCount === 0) {
    selMenu.value.visible = false
    pendingRange = null
    return
  }
  const text = sel.toString().trim()
  if (!text) {
    selMenu.value.visible = false
    pendingRange = null
    return
  }
  const root = getContentRoot()
  if (!root) return
  const range = sel.getRangeAt(0)
  if (!root.contains(range.startContainer) || !root.contains(range.endContainer)) {
    selMenu.value.visible = false
    pendingRange = null
    return
  }
  // Ignore selections inside UI popovers/buttons/math-only
  const startEl =
    range.startContainer.nodeType === Node.ELEMENT_NODE
      ? (range.startContainer as Element)
      : range.startContainer.parentElement
  if (startEl?.closest('.cite-popover, .book-annotation-ui, button, textarea, input')) {
    return
  }

  const rect = range.getBoundingClientRect()
  if (rect.width === 0 && rect.height === 0) return

  pendingRange = range.cloneRange()
  const pos = clampPopoverPosition(rect, 250, 44)
  selMenu.value = {
    visible: true,
    top: pos.top,
    left: pos.left,
    text,
  }
  inspector.value.visible = false
}

function scheduleSelectionCheck() {
  if (selectionTimer) clearTimeout(selectionTimer)
  selectionTimer = setTimeout(handleSelectionCheck, 160)
}

function createHighlight(color: HighlightColor, openNoteAfter = false) {
  if (!highlighter || !pendingRange) return
  const rangeToUse = pendingRange
  const rect = rangeToUse.getBoundingClientRect()
  try {
    const source = highlighter.fromRange(rangeToUse, { selection: 'clear' })
    const doms = highlighter.getDoms(source.id)
    if (!doms || doms.length === 0) {
      showToast('未能高亮所选区域（请避开纯公式内部，连同前后文字一起选中）')
      selMenu.value.visible = false
      pendingRange = null
      return
    }
    const now = new Date().toISOString()
    const item: BookAnnotationItem = {
      id: source.id,
      path: currentPath.value,
      pageTitle: currentTitle.value,
      startMeta: source.startMeta,
      endMeta: source.endMeta,
      text: source.text || selMenu.value.text,
      color,
      note: '',
      createdAt: now,
      updatedAt: now,
    }
    annotations.value.push(item)
    applyClassesForItem(item)
    saveToStorage()
    selMenu.value.visible = false
    pendingRange = null

    if (openNoteAfter) {
      const domRect = doms[0]?.getBoundingClientRect() || rect
      openInspector(item, domRect, true)
    } else {
      showToast('已添加本地高亮')
    }
  } catch {
    showToast('所选区域暂不支持高亮，请尝试只选中正文段落文字')
    selMenu.value.visible = false
    pendingRange = null
  }
}

async function copySelection() {
  const txt = selMenu.value.text
  if (!txt) return
  try {
    await navigator.clipboard.writeText(txt)
    showToast('已复制选中文字')
  } catch {
    showToast('复制失败，请使用系统复制')
  }
  selMenu.value.visible = false
  window.getSelection()?.removeAllRanges()
}

function openInspector(item: BookAnnotationItem, rect: DOMRect, focusTextarea = false) {
  const popW = Math.min(320, window.innerWidth - 24)
  const pos = clampPopoverPosition(rect, popW, 210)
  inspector.value = {
    visible: true,
    id: item.id,
    top: pos.top,
    left: pos.left,
    noteDraft: item.note,
  }
  if (focusTextarea) {
    nextTick(() => noteInputRef.value?.focus())
  }
}

function updateColor(color: HighlightColor) {
  const item = activeAnnotation.value
  if (!item) return
  item.color = color
  item.updatedAt = new Date().toISOString()
  applyClassesForItem(item)
  saveToStorage()
}

function saveNote() {
  const item = activeAnnotation.value
  if (!item) return
  item.note = inspector.value.noteDraft.trim()
  item.updatedAt = new Date().toISOString()
  applyClassesForItem(item)
  saveToStorage()
  inspector.value.visible = false
  showToast(item.note ? '批注已保存到本地' : '已清除批注文字')
}

function deleteAnnotation(id: string) {
  if (highlighter) {
    try {
      highlighter.remove(id)
    } catch {
      // ignore if not on current page
    }
  }
  annotations.value = annotations.value.filter((a) => a.id !== id)
  saveToStorage()
  if (inspector.value.id === id) {
    inspector.value.visible = false
  }
  showToast('已删除高亮与批注')
}

function scrollToHighlight(id: string) {
  const doms = highlighter?.getDoms(id) || []
  const el = doms[0]
  if (!el) {
    showToast('未在当前页面定位到该高亮')
    return
  }
  el.scrollIntoView({ behavior: 'smooth', block: 'center' })
  doms.forEach((d) => {
    d.classList.add('hl-pulse')
    setTimeout(() => d.classList.remove('hl-pulse'), 1400)
  })
}

async function jumpToAnnotation(item: BookAnnotationItem) {
  drawerOpen.value = false
  if (item.path === currentPath.value) {
    scrollToHighlight(item.id)
  } else {
    pendingJumpId = item.id
    await router.go(withBase(item.path))
  }
}

function exportJson() {
  const payload = {
    book: '强化学习的数学原理（中文 LaTeX 重排版）',
    version: 1,
    exportedAt: new Date().toISOString(),
    annotations: annotations.value,
  }
  downloadFile(
    JSON.stringify(payload, null, 2),
    `rlbook-zh-annotations-${new Date().toISOString().slice(0, 10)}.json`,
    'application/json'
  )
  showToast(`已导出 ${annotations.value.length} 条批注（JSON）`)
}

function exportMarkdown() {
  const byPage = new Map<string, { title: string; items: BookAnnotationItem[] }>()
  for (const a of annotations.value) {
    if (!byPage.has(a.path)) {
      byPage.set(a.path, { title: a.pageTitle || a.path, items: [] })
    }
    byPage.get(a.path)!.items.push(a)
  }
  const lines: string[] = [
    '# 《强化学习的数学原理》读书批注',
    '',
    `> 导出时间：${new Date().toLocaleString('zh-CN')} · 共 ${annotations.value.length} 条`,
    '',
  ]
  for (const [, group] of byPage) {
    lines.push(`## ${group.title}`, '')
    for (const item of group.items) {
      lines.push(`> ${item.text.replace(/\n+/g, ' ')}`)
      if (item.note) {
        lines.push('', `- **批注**：${item.note}`)
      }
      lines.push('', `<sub>${new Date(item.updatedAt).toLocaleString('zh-CN')}</sub>`, '', '---', '')
    }
  }
  downloadFile(
    lines.join('\n'),
    `rlbook-zh-notes-${new Date().toISOString().slice(0, 10)}.md`,
    'text/markdown;charset=utf-8'
  )
  showToast('已导出 Markdown 读书笔记')
}

function triggerImport() {
  fileInputRef.value?.click()
}

async function handleImportFile(e: Event) {
  const input = e.target as HTMLInputElement
  const file = input.files?.[0]
  if (!file) return
  try {
    const text = await file.text()
    const parsed = JSON.parse(text)
    const incoming: BookAnnotationItem[] = Array.isArray(parsed)
      ? parsed
      : Array.isArray(parsed.annotations)
        ? parsed.annotations
        : []
    if (!incoming.length) {
      showToast('未在 JSON 文件中发现批注数据')
      return
    }
    const existingIds = new Set(annotations.value.map((a) => a.id))
    let added = 0
    for (const item of incoming) {
      if (item && item.id && item.startMeta && item.endMeta && !existingIds.has(item.id)) {
        annotations.value.push(item)
        existingIds.add(item.id)
        added++
      }
    }
    saveToStorage()
    await initPageHighlighter()
    showToast(`已导入 ${added} 条新批注`)
  } catch {
    showToast('导入失败：JSON 格式无效')
  } finally {
    input.value = ''
  }
}

function clearCurrentPage() {
  if (!pageAnnotations.value.length) return
  if (!window.confirm(`确定清空当前章节的 ${pageAnnotations.value.length} 条高亮与批注吗？`)) {
    return
  }
  for (const a of pageAnnotations.value) {
    try {
      highlighter?.remove(a.id)
    } catch {
      // ignore
    }
  }
  annotations.value = annotations.value.filter((a) => a.path !== currentPath.value)
  saveToStorage()
  inspector.value.visible = false
  showToast('已清空本章批注')
}

function downloadFile(content: string, filename: string, mime: string) {
  const blob = new Blob([content], { type: mime })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = filename
  document.body.appendChild(a)
  a.click()
  a.remove()
  URL.revokeObjectURL(url)
}

function handleGlobalClick(e: MouseEvent) {
  const target = e.target as HTMLElement | null
  if (!target) return
  if (target.closest('.book-annotation-ui') || target.closest('mark.book-hl')) return
  inspector.value.visible = false
}

function formatTime(iso: string) {
  try {
    return new Date(iso).toLocaleString('zh-CN', {
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit',
    })
  } catch {
    return ''
  }
}

onMounted(() => {
  loadFromStorage()
  initPageHighlighter()
  document.addEventListener('mouseup', scheduleSelectionCheck)
  document.addEventListener('touchend', scheduleSelectionCheck)
  document.addEventListener('selectionchange', scheduleSelectionCheck)
  document.addEventListener('click', handleGlobalClick)
})

onUnmounted(() => {
  disposeHighlighter()
  if (selectionTimer) clearTimeout(selectionTimer)
  if (toastTimer) clearTimeout(toastTimer)
  document.removeEventListener('mouseup', scheduleSelectionCheck)
  document.removeEventListener('touchend', scheduleSelectionCheck)
  document.removeEventListener('selectionchange', scheduleSelectionCheck)
  document.removeEventListener('click', handleGlobalClick)
})

watch(
  () => route.path,
  () => {
    initPageHighlighter()
  }
)

defineExpose({
  openDrawer: () => {
    drawerOpen.value = true
  },
  totalCount: computed(() => annotations.value.length),
  pageCount: computed(() => pageAnnotations.value.length),
})
</script>

<template>
  <div class="book-annotation-ui">
    <!-- Floating button to open Annotation Drawer -->
    <button
      type="button"
      class="anno-fab"
      :title="`本地批注（本章 ${pageAnnotations.length} / 全书 ${annotations.length}）`"
      @click="drawerOpen = true"
    >
      <span class="anno-fab-icon">✎</span>
      <span class="anno-fab-label">批注</span>
      <span v-if="annotations.length > 0" class="anno-fab-badge">{{ annotations.length }}</span>
    </button>

    <!-- Selection floating toolbar -->
    <Teleport to="body">
      <div
        v-if="selMenu.visible"
        class="anno-sel-menu book-annotation-ui"
        :style="{ top: selMenu.top + 'px', left: selMenu.left + 'px' }"
        @mousedown.prevent
        @touchstart.stop
      >
        <button
          v-for="c in COLORS"
          :key="c.key"
          type="button"
          class="anno-color-dot"
          :style="{ backgroundColor: c.swatch }"
          :title="c.label"
          @click="createHighlight(c.key, false)"
        />
        <span class="anno-sep" />
        <button type="button" class="anno-action-btn" @click="createHighlight('yellow', true)">
          批注
        </button>
        <button type="button" class="anno-action-btn" @click="copySelection">
          复制
        </button>
      </div>

      <!-- Existing highlight inspector & note editor -->
      <div
        v-if="inspector.visible && activeAnnotation"
        class="anno-inspector book-annotation-ui"
        :style="{ top: inspector.top + 'px', left: inspector.left + 'px' }"
        @click.stop
      >
        <div class="anno-ins-top">
          <div class="anno-ins-colors">
            <button
              v-for="c in COLORS"
              :key="c.key"
              type="button"
              class="anno-color-dot"
              :class="{ active: activeAnnotation.color === c.key }"
              :style="{ backgroundColor: c.swatch }"
              :title="c.label"
              @click="updateColor(c.key)"
            />
          </div>
          <div class="anno-ins-actions">
            <button
              type="button"
              class="anno-icon-btn danger"
              title="删除高亮"
              @click="deleteAnnotation(activeAnnotation.id)"
            >
              删除
            </button>
            <button
              type="button"
              class="anno-icon-btn"
              title="关闭"
              @click="inspector.visible = false"
            >
              ×
            </button>
          </div>
        </div>
        <div class="anno-ins-quote">“{{ activeAnnotation.text }}”</div>
        <textarea
          ref="noteInputRef"
          v-model="inspector.noteDraft"
          class="anno-ins-textarea"
          rows="3"
          placeholder="写下你的理解、推导补充或疑问（保存在本地浏览器）..."
        />
        <div class="anno-ins-footer">
          <span class="anno-ins-time">{{ formatTime(activeAnnotation.updatedAt) }}</span>
          <button type="button" class="anno-save-btn" @click="saveNote">保存批注</button>
        </div>
      </div>

      <!-- Slide-over Annotation Drawer -->
      <div
        v-if="drawerOpen"
        class="anno-drawer-backdrop book-annotation-ui"
        @click="drawerOpen = false"
      >
        <aside class="anno-drawer" @click.stop>
          <header class="anno-drawer-header">
            <h3>批注</h3>
            <button
              type="button"
              class="anno-close-btn"
              aria-label="关闭批注面板"
              @click="drawerOpen = false"
            >
              ×
            </button>
          </header>

          <div class="anno-drawer-tabs">
            <button
              type="button"
              :class="{ active: drawerScope === 'page' }"
              @click="drawerScope = 'page'"
            >
              本章（{{ pageAnnotations.length }}）
            </button>
            <button
              type="button"
              :class="{ active: drawerScope === 'all' }"
              @click="drawerScope = 'all'"
            >
              全书（{{ annotations.length }}）
            </button>
          </div>

          <div class="anno-drawer-filters">
            <input
              v-model="searchQuery"
              type="search"
              class="anno-search-input"
              placeholder="搜索高亮文字或批注..."
            />
            <div class="anno-filter-dots">
              <button
                type="button"
                class="anno-filter-all"
                :class="{ active: filterColor === 'all' }"
                @click="filterColor = 'all'"
              >
                全部
              </button>
              <button
                v-for="c in COLORS"
                :key="c.key"
                type="button"
                class="anno-color-dot small"
                :class="{ active: filterColor === c.key }"
                :style="{ backgroundColor: c.swatch }"
                :title="c.label"
                @click="filterColor = filterColor === c.key ? 'all' : c.key"
              />
            </div>
          </div>

          <div class="anno-drawer-list">
            <div v-if="filteredAnnotations.length === 0" class="anno-empty">
              <p>暂无批注</p>
            </div>

            <article
              v-for="item in filteredAnnotations"
              :key="item.id"
              class="anno-card"
              :class="`border-${item.color}`"
            >
              <div class="anno-card-meta">
                <span class="anno-card-page">{{ item.pageTitle }}</span>
                <span class="anno-card-time">{{ formatTime(item.updatedAt) }}</span>
              </div>
              <blockquote class="anno-card-quote" @click="jumpToAnnotation(item)">
                {{ item.text }}
              </blockquote>
              <p v-if="item.note" class="anno-card-note">{{ item.note }}</p>
              <div class="anno-card-ops">
                <button type="button" class="anno-card-btn" @click="jumpToAnnotation(item)">
                  定位原文
                </button>
                <button
                  type="button"
                  class="anno-card-btn danger"
                  @click="deleteAnnotation(item.id)"
                >
                  删除
                </button>
              </div>
            </article>
          </div>

          <footer class="anno-drawer-footer">
            <button
              type="button"
              class="anno-foot-btn"
              :disabled="annotations.length === 0"
              @click="exportMarkdown"
            >
              导出 Markdown
            </button>
            <button
              type="button"
              class="anno-foot-btn"
              :disabled="annotations.length === 0"
              @click="exportJson"
            >
              备份 JSON
            </button>
            <button type="button" class="anno-foot-btn" @click="triggerImport">
              导入恢复
            </button>
            <button
              v-if="pageAnnotations.length > 0"
              type="button"
              class="anno-foot-btn danger"
              @click="clearCurrentPage"
            >
              清空本章
            </button>
            <input
              ref="fileInputRef"
              type="file"
              accept="application/json,.json"
              style="display: none"
              @change="handleImportFile"
            />
          </footer>
        </aside>
      </div>

      <!-- Toast notification -->
      <div v-if="toastMsg" class="anno-toast book-annotation-ui">{{ toastMsg }}</div>
    </Teleport>
  </div>
</template>
