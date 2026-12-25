<script setup lang="ts">
import { computed, ref } from 'vue'
import { withBase } from 'vitepress'

interface FigureImg {
  src: string
  width?: string
  sub?: string
}

const props = defineProps<{
  id?: string
  label?: string
  src?: string
  maxWidth?: string
  images?: FigureImg[]
}>()

const lightboxSrc = ref<string | null>(null)

const list = computed<FigureImg[]>(() => {
  if (props.images && props.images.length) {
    return props.images.map((item) => ({
      ...item,
      src: withBase(item.src),
    }))
  }
  if (props.src) {
    return [
      {
        src: withBase(props.src),
        width: props.maxWidth || '80%',
      },
    ]
  }
  return []
})

function openZoom(url: string) {
  lightboxSrc.value = url
}

function closeZoom() {
  lightboxSrc.value = null
}
</script>

<template>
  <figure class="book-figure" :id="id">
    <div class="book-figure-items">
      <div v-for="(img, idx) in list" :key="idx" class="book-figure-item">
        <div class="book-figure-frame" :style="{ maxWidth: img.width || '85%' }">
          <img
            :src="img.src"
            :alt="label || '插图'"
            loading="lazy"
            decoding="async"
            class="book-figure-img"
            title="点击放大查看"
            @click="openZoom(img.src)"
          />
        </div>
        <div v-if="img.sub" class="book-figure-sub" v-html="img.sub" />
      </div>
    </div>
    <figcaption v-if="label || $slots.caption" class="book-figure-caption">
      <span v-if="label" class="caption-label">{{ label }}</span>
      <slot name="caption" />
    </figcaption>

    <Teleport to="body">
      <div v-if="lightboxSrc" class="book-lightbox" @click="closeZoom">
        <button type="button" class="book-lightbox-close" aria-label="关闭大图" @click.stop="closeZoom">×</button>
        <img :src="lightboxSrc" class="book-lightbox-img" @click.stop />
      </div>
    </Teleport>
  </figure>
</template>
