<script setup lang="ts">
import { ref } from 'vue'

defineProps<{
  index?: number
}>()

const showAnswer = ref(false)

function toggleAnswer() {
  if (typeof window !== 'undefined' && window.getSelection()?.toString().trim()) {
    return
  }
  showAnswer.value = !showAnswer.value
}
</script>

<template>
  <div class="qa-card" :class="{ 'is-open': showAnswer }">
    <div
      class="qa-question"
      role="button"
      tabindex="0"
      :aria-expanded="showAnswer"
      @click="toggleAnswer"
      @keydown.enter.prevent="showAnswer = !showAnswer"
      @keydown.space.prevent="showAnswer = !showAnswer"
    >
      <span class="qa-badge">问{{ index ? ` ${index}` : '' }}</span>
      <div class="qa-q-text"><slot name="question" /></div>
      <span class="qa-toggle">
        {{ showAnswer ? '收起' : '查看解答' }}
        <span class="qa-chevron" aria-hidden="true">{{ showAnswer ? '▴' : '▾' }}</span>
      </span>
    </div>
    <div v-show="showAnswer" class="qa-answer">
      <span class="qa-ans-badge">答</span>
      <div class="qa-a-text"><slot /></div>
    </div>
  </div>
</template>
