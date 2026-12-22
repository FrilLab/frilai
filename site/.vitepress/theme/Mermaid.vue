<script setup>
import { nextTick, onMounted, ref, useId, watch } from 'vue'
import { useData } from 'vitepress'

const props = defineProps({ source: { type: String, required: true } })
const { isDark } = useData()
const id = `mermaid-${useId()}`
const text = decodeURIComponent(props.source)
const svg = ref('')

async function render() {
  // Loaded only on pages that have a diagram.
  const { default: mermaid } = await import('mermaid')
  await document.fonts.ready
  mermaid.initialize({
    startOnLoad: false,
    securityLevel: 'strict',
    theme: isDark.value ? 'dark' : 'neutral',
    fontFamily: getComputedStyle(document.body).fontFamily
  })
  // A wide diagram shrunk to a phone is unreadable: stop at 3/4 of its
  // natural size and let the box scroll.
  svg.value = (await mermaid.render(id, text)).svg.replace(
    /max-width: ([\d.]+)px;/,
    (style, width) => `${style} min-width: ${Math.round(width * 0.75)}px;`
  )
}

onMounted(render)
watch(isDark, () => nextTick(render))
</script>

<template>
  <div v-if="svg" class="mermaid-diagram" v-html="svg" />
  <pre v-else class="mermaid-source">{{ text }}</pre>
</template>
