<script setup lang="ts">
import { ref } from 'vue'

const collapsed = ref(false)
</script>

<template>
  <div class="proof-box">
    <div class="proof-header">
      <span class="proof-title"><slot name="title">证明</slot></span>
      <button
        type="button"
        class="proof-toggle"
        :aria-expanded="!collapsed"
        @click="collapsed = !collapsed"
      >
        {{ collapsed ? '展开证明' : '收起' }}
      </button>
    </div>
    <div v-show="!collapsed" class="proof-body">
      <slot />
      <span class="proof-qed" aria-hidden="true">□</span>
    </div>
  </div>
</template>
