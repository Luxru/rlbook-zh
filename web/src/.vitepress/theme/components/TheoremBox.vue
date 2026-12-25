<script setup lang="ts">
defineProps<{
  kind?: string
  id?: string
}>()
</script>

<template>
  <section class="book-box theorem-box" :class="kind ? `kind-${kind}` : ''" :id="id">
    <div class="theorem-title">
      <slot name="title" />
    </div>
    <div class="theorem-body">
      <slot />
    </div>
  </section>
</template>
