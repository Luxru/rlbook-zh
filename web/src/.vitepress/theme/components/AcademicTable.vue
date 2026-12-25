<script setup lang="ts">
defineProps<{
  id?: string
  label?: string
}>()
</script>

<template>
  <figure class="academic-table-wrap" :id="id">
    <div class="academic-table-scroll">
      <slot />
    </div>
    <figcaption v-if="label || $slots.caption" class="academic-table-caption">
      <span v-if="label" class="caption-label">{{ label }}</span>
      <slot name="caption" />
    </figcaption>
  </figure>
</template>
