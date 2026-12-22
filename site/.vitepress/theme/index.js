import { h } from 'vue'
import DefaultTheme from 'vitepress/theme-without-fonts'
import License from './License.vue'
import Mermaid from './Mermaid.vue'
import './style.css'

export default {
  extends: DefaultTheme,
  Layout: () =>
    h(DefaultTheme.Layout, null, {
      'doc-after': () => h(License),
      'home-features-after': () => h(License)
    }),
  enhanceApp({ app }) {
    app.component('Mermaid', Mermaid)
  }
}
