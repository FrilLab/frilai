import { defineConfig } from 'vitepress'
import { slug } from 'github-slugger'
import { BASE, REPO_URL } from '../paths.mjs'
import { sidebar } from '../nav.mjs'
import { frilai } from '../markdown.mjs'
import { indexTokens, queryTokens } from '../search.mjs'

const nav = (lang, text) => [{ text, link: `/${lang}/` }]

const ko = {
  nav: nav('ko', '목차'),
  sidebar: sidebar('ko'),
  outline: { level: [2, 3], label: '이 페이지' },
  docFooter: { prev: '이전', next: '다음' },
  darkModeSwitchLabel: '화면 모드',
  lightModeSwitchTitle: '밝은 화면으로 바꾸기',
  darkModeSwitchTitle: '어두운 화면으로 바꾸기',
  sidebarMenuLabel: '목차',
  returnToTopLabel: '맨 위로',
  langMenuLabel: '언어 바꾸기',
  skipToContentLabel: '본문으로 건너뛰기'
}

const en = {
  nav: nav('en', 'Contents'),
  sidebar: sidebar('en'),
  outline: { level: [2, 3], label: 'On this page' }
}

export default defineConfig({
  base: BASE,
  srcDir: '.src',
  head: [
    [
      'link',
      {
        rel: 'icon',
        href: "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='6' fill='%233451b2'/><text x='16' y='23' font-family='sans-serif' font-size='20' font-weight='700' fill='white' text-anchor='middle'>F</text></svg>"
      }
    ]
  ],
  title: 'FrilAI',
  description: 'A free, bilingual (Korean/English) AI textbook',
  locales: {
    ko: {
      label: '한국어',
      lang: 'ko',
      description: '무료 이중 언어(한국어/영어) AI 교과서',
      themeConfig: ko
    },
    en: { label: 'English', lang: 'en', themeConfig: en }
  },
  markdown: {
    math: true,
    anchor: { slugify: slug },
    codeCopyButtonTitle: 'Copy / 복사',
    theme: { light: 'github-light', dark: 'github-dark' },
    config: (md) => md.use(frilai)
  },
  themeConfig: {
    socialLinks: [{ icon: 'github', link: REPO_URL }],
    search: {
      provider: 'local',
      options: {
        miniSearch: {
          options: { tokenize: indexTokens },
          searchOptions: { tokenize: queryTokens, prefix: true, fuzzy: 0.2 }
        },
        locales: {
          ko: {
            translations: {
              button: { buttonText: '검색', buttonAriaLabel: '검색' },
              modal: {
                displayDetails: '자세히 보기',
                resetButtonTitle: '검색어 지우기',
                backButtonTitle: '닫기',
                noResultsText: '검색 결과가 없습니다:',
                footer: { selectText: '선택', navigateText: '이동', closeText: '닫기' }
              }
            }
          }
        }
      }
    }
  }
})
