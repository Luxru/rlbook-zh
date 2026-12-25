<script setup lang="ts">
defineProps<{
  title?: string
  id?: string
}>()
</script>

<template>
  <section class="book-box algo-box" :id="id">
    <div class="box-header algo-header">
      <slot name="title">{{ title || '算法' }}</slot>
    </div>
    <div class="box-body algo-body">
      <slot />
    </div>
  </section>
</template>
