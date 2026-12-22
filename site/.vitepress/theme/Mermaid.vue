<script setup>
import { nextTick, onMounted, ref, useId, watch } from 'vue'
import { useData } from 'vitepress'

const props = defineProps({ source: { type: String, required: true } })
const { isDark } = useData()
const id = `mermaid-${useId()}`
let renders = 0
const text = decodeURIComponent(props.source)
const svg = ref('')

async function render() {
  const current = ++renders
  // Loaded only on pages that have a diagram.
  const { default: mermaid } = await import('mermaid')
  await document.fonts.ready
  mermaid.initialize({
    startOnLoad: false,
    securityLevel: 'strict',
    theme: isDark.value ? 'dark' : 'neutral',
    fontFamily: getComputedStyle(document.body).fontFamily
  })
  // A new id each time: Mermaid must not collide with the diagram still on the
  // page.
  const result = await mermaid.render(`${id}-${current}`, text)
  // The theme changed again while this one was rendering.
  if (current !== renders) return
  // A wide diagram shrunk to a phone is unreadable: stop at 3/4 of its
  // natural size and let the box scroll.
  svg.value = result.svg.replace(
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
