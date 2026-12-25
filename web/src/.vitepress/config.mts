import { defineConfig } from 'vitepress'

function escapeAttr(str: string): string {
  return str
    .replace(/&/g, '&amp;')
    .replace(/"/g, '&quot;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/\r?\n/g, '&#10;')
}

function katexPlugin(md: any) {
  const renderComponent = (tex: string, displayMode: boolean) => {
    const attr = escapeAttr(tex.trim())
    return displayMode
      ? `<MathFormula display tex="${attr}" />`
      : `<MathFormula tex="${attr}" />`
  }

  // Block display math: $$ ... $$
  md.block.ruler.after('blockquote', 'katex_block', (state: any, startLine: number, endLine: number, silent: boolean) => {
    const startPos = state.bMarks[startLine] + state.tShift[startLine]
    const maxPos = state.eMarks[startLine]
    const firstLine = state.src.slice(startPos, maxPos).trim()
    if (!firstLine.startsWith('$$')) return false

    if (silent) return true

    // Single-line $$ ... $$
    if (firstLine.length > 4 && firstLine.endsWith('$$')) {
      const token = state.push('katex_block', 'div', 0)
      token.block = true
      token.content = ''
      token.meta = { tex: firstLine.slice(2, -2).trim() }
      token.map = [startLine, startLine + 1]
      state.line = startLine + 1
      return true
    }

    let nextLine = startLine + 1
    let found = false
    const lines: string[] = []
    const restFirst = firstLine.slice(2).trim()
    if (restFirst) lines.push(restFirst)

    while (nextLine < endLine) {
      const pos = state.bMarks[nextLine] + state.tShift[nextLine]
      const max = state.eMarks[nextLine]
      const lineText = state.src.slice(pos, max)
      const trimmed = lineText.trim()
      if (trimmed.endsWith('$$')) {
        const before = trimmed.slice(0, -2).trim()
        if (before) lines.push(before)
        found = true
        break
      }
      lines.push(lineText)
      nextLine++
    }

    if (!found) return false

    const token = state.push('katex_block', 'div', 0)
    token.block = true
    token.content = ''
    token.meta = { tex: lines.join('\n').trim() }
    token.map = [startLine, nextLine + 1]
    state.line = nextLine + 1
    return true
  })

  // Inline math: $ ... $
  md.inline.ruler.after('escape', 'katex_inline', (state: any, silent: boolean) => {
    const start = state.pos
    if (state.src[start] !== '$') return false
    if (state.src[start + 1] === '$') return false

    let match = start + 1
    while (match < state.posMax) {
      if (state.src[match] === '\\') {
        match += 2
        continue
      }
      if (state.src[match] === '$') break
      if (state.src[match] === '\n') return false
      match++
    }
    if (match >= state.posMax || match === start + 1) return false

    const content = state.src.slice(start + 1, match)
    if (!silent) {
      const token = state.push('katex_inline', 'span', 0)
      token.content = ''
      token.meta = { tex: content }
    }
    state.pos = match + 1
    return true
  })

  md.renderer.rules.katex_block = (tokens: any[], idx: number) =>
    renderComponent(tokens[idx].meta?.tex ?? tokens[idx].content, true) + '\n'
  md.renderer.rules.katex_inline = (tokens: any[], idx: number) =>
    renderComponent(tokens[idx].meta?.tex ?? tokens[idx].content, false)
}

export default defineConfig({
  lang: 'zh-CN',
  title: '强化学习的数学原理',
  description: 'Mathematical Foundations of Reinforcement Learning 中文 LaTeX 重排网页阅读版，支持移动端排版与本地批注',
  base: '/rlbook-zh/',
  outDir: '../../docs',
  cleanUrls: false,
  lastUpdated: false,
  head: [
    ['meta', { name: 'viewport', content: 'width=device-width, initial-scale=1.0, viewport-fit=cover' }],
    ['meta', { name: 'theme-color', content: '#1a2b7a' }],
    ['link', { rel: 'preconnect', href: 'https://fonts.googleapis.com' }],
    ['link', { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' }],
    [
      'link',
      {
        rel: 'stylesheet',
        href: 'https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;600;700&display=swap',
      },
    ],
  ],
  markdown: {
    config: (md) => {
      md.use(katexPlugin)
    },
  },
  themeConfig: {
    siteTitle: '强化学习的数学原理',
    nav: [],
    sidebar: [
      {
        text: '前言与导读',
        items: [
          { text: '前言', link: '/preface' },
          { text: '本书概览', link: '/overview' },
        ],
      },
      {
        text: '第一部分：基础工具',
        items: [
          { text: '第 1 章　基本概念', link: '/ch01' },
          { text: '第 2 章　状态值与贝尔曼方程', link: '/ch02' },
          { text: '第 3 章　最优状态值与贝尔曼最优方程', link: '/ch03' },
        ],
      },
      {
        text: '第二部分：算法与方法',
        items: [
          { text: '第 4 章　值迭代与策略迭代', link: '/ch04' },
          { text: '第 5 章　蒙特卡洛方法', link: '/ch05' },
          { text: '第 6 章　随机近似', link: '/ch06' },
          { text: '第 7 章　时序差分方法', link: '/ch07' },
          { text: '第 8 章　值函数方法', link: '/ch08' },
          { text: '第 9 章　策略梯度方法', link: '/ch09' },
          { text: '第 10 章　演员-评论家方法', link: '/ch10' },
        ],
      },
      {
        text: '附录与参考',
        items: [
          { text: '附录 A　概率论预备知识', link: '/appA' },
          { text: '附录 B　测度论概率', link: '/appB' },
          { text: '附录 C　序列的收敛性', link: '/appC' },
          { text: '附录 D　梯度下降预备知识', link: '/appD' },
          { text: '定义与算法索引', link: '/glossary' },
          { text: '符号表', link: '/symbols' },
          { text: '参考文献', link: '/references' },
        ],
      },
    ],
    outline: {
      level: [2, 3],
      label: '本页目录',
    },
    docFooter: {
      prev: '上一章',
      next: '下一章',
    },
    sidebarMenuLabel: '全书目录',
    returnToTopLabel: '回到顶部',
    darkModeSwitchLabel: '深色模式',
    lightModeSwitchTitle: '切换至浅色模式',
    darkModeSwitchTitle: '切换至深色模式',
    search: {
      provider: 'local',
      options: {
        miniSearch: {
          options: {
            tokenize: (text: string) => {
              const tokens: string[] = []
              const seg = new Intl.Segmenter('zh-CN', { granularity: 'word' })
              const words: string[] = []
              for (const { segment, isWordLike } of seg.segment(text)) {
                if (!isWordLike) {
                  words.length = 0
                  continue
                }
                const w = segment.trim().toLowerCase()
                if (!w) continue
                tokens.push(w)
                if (/[\u4e00-\u9fff]/.test(w)) {
                  // Combine up to 6 adjacent Chinese word segments (<= 10 chars)
                  // so multi-word terms like "贝尔曼最优方程" / "马尔可夫决策过程" match directly
                  let phrase = w
                  for (let k = words.length - 1; k >= Math.max(0, words.length - 5); k--) {
                    phrase = words[k] + phrase
                    if (phrase.length <= 10) tokens.push(phrase)
                  }
                  words.push(w)
                } else {
                  words.length = 0
                }
              }
              return tokens
            },
          },
          searchOptions: {
            fuzzy: 0.15,
            prefix: true,
            boost: { title: 4, text: 2, titles: 1 },
          },
        },
        translations: {
          button: {
            buttonText: '搜索全书',
            buttonAriaLabel: '搜索全书内容',
          },
          modal: {
            noResultsText: '未找到相关内容',
            resetButtonTitle: '清除查询条件',
            footer: {
              selectText: '选择',
              navigateText: '切换',
              closeText: '关闭',
            },
          },
        },
      },
    },
    socialLinks: [
      { icon: 'github', link: 'https://github.com/Luxru/rlbook-zh' },
    ],
  },
})
