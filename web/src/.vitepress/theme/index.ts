import { h } from 'vue'
import type { Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
import SummaryBox from './components/SummaryBox.vue'
import AlgoBox from './components/AlgoBox.vue'
import AdvBox from './components/AdvBox.vue'
import TheoremBox from './components/TheoremBox.vue'
import ProofBox from './components/ProofBox.vue'
import QaItem from './components/QaItem.vue'
import AcademicTable from './components/AcademicTable.vue'
import BookFigure from './components/BookFigure.vue'
import CiteRef from './components/CiteRef.vue'
import BookAnnotation from './components/BookAnnotation.vue'
import ReaderToolbar from './components/ReaderToolbar.vue'
import MathFormula from './components/MathFormula.vue'
import 'katex/dist/katex.min.css'
import './style.css'

export default {
  extends: DefaultTheme,
  Layout: () =>
    h(DefaultTheme.Layout, null, {
      'layout-bottom': () => [h(ReaderToolbar), h(BookAnnotation)],
    }),
  enhanceApp({ app }) {
    app.component('SummaryBox', SummaryBox)
    app.component('AlgoBox', AlgoBox)
    app.component('AdvBox', AdvBox)
    app.component('TheoremBox', TheoremBox)
    app.component('ProofBox', ProofBox)
    app.component('QaItem', QaItem)
    app.component('AcademicTable', AcademicTable)
    app.component('BookFigure', BookFigure)
    app.component('CiteRef', CiteRef)
    app.component('MathFormula', MathFormula)
  },
} satisfies Theme
