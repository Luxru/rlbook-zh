<script setup lang="ts">
defineProps<{
  title?: string
  id?: string
}>()
</script>

<template>
  <aside class="book-box adv-box" :id="id">
    <div v-if="title || $slots.title" class="adv-title">
      <slot name="title">{{ title }}</slot>
    </div>
    <div class="adv-body">
      <slot />
    </div>
  </aside>
</template>
