<script setup lang="ts">
defineProps<{
  title?: string
}>()
</script>

<template>
  <section class="book-box summary-box">
    <div class="box-header summary-header">
      <slot name="title">{{ title || '本章小结' }}</slot>
    </div>
    <div class="box-body summary-body">
      <slot />
    </div>
  </section>
</template>
