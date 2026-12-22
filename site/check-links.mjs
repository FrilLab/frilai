// VitePress reports missing pages but not missing anchors. This checks every
// internal link and #fragment in the built site.
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { BASE } from './paths.mjs'

const dist = fileURLToPath(new URL('./.vitepress/dist', import.meta.url))
const pages = fs.readdirSync(dist, { recursive: true }).filter((f) => f.endsWith('.html'))
const decode = (s) => s.replaceAll('&amp;', '&').replaceAll('&quot;', '"')

const ids = new Map()
const idsOf = (file) => {
  if (!ids.has(file)) {
    const html = fs.readFileSync(path.join(dist, file), 'utf8')
    ids.set(file, new Set([...html.matchAll(/\sid="([^"]*)"/g)].map((m) => decode(m[1]))))
  }
  return ids.get(file)
}

const broken = []
let checked = 0
for (const page of pages) {
  const html = fs.readFileSync(path.join(dist, page), 'utf8')
  const from = new URL(BASE + page, 'http://site.invalid')
  for (const [, href] of html.matchAll(/<a\s[^>]*?href="([^"]*)"/g)) {
    const url = new URL(decode(href), from)
    if (url.host !== from.host) continue
    checked++
    let file = decodeURIComponent(url.pathname)
    if (!file.startsWith(BASE)) {
      broken.push(`${page}: ${href} is outside ${BASE}`)
      continue
    }
    file = file.slice(BASE.length)
    if (file === '' || file.endsWith('/')) file += 'index.html'
    if (!fs.existsSync(path.join(dist, file))) {
      broken.push(`${page}: ${href} has no target page`)
    } else if (url.hash && !idsOf(file).has(decodeURIComponent(url.hash.slice(1)))) {
      broken.push(`${page}: ${decodeURIComponent(href)} has no matching anchor`)
    }
  }
}

if (broken.length) {
  console.error(broken.join('\n'))
  process.exit(1)
}
console.log(`${checked} internal links in ${pages.length} pages are valid`)
