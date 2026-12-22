<script setup>
import { useData } from 'vitepress'
const { lang } = useData()
const cc = 'https://creativecommons.org/licenses/by/4.0/'
const mit = 'https://github.com/FrilLab/frilai/blob/main/LICENSE'
</script>

<template>
  <footer class="license">
    <p v-if="lang === 'ko'">
      FrilLab과 기여자들 · 본문, 그림, 도표: <a :href="cc">CC BY 4.0</a> · 코드: <a :href="mit">MIT</a>
    </p>
    <p v-else>
      FrilLab and contributors · Text, figures and diagrams: <a :href="cc">CC BY 4.0</a> · Code:
      <a :href="mit">MIT</a>
    </p>
  </footer>
</template>
