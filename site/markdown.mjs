// markdown-it additions that keep chapters rendering as they do on GitHub.
import fs from 'node:fs'
import path from 'node:path'
import { ROOT, LANGS, REPO_URL, BRANCH } from './paths.mjs'

const inBook = (file) => LANGS.includes(file.split('/')[0])

// Relative links that stay inside ko/ and en/ remain page links; links that
// leave those trees point at the file on GitHub.
function rewrite(href, page) {
  if (/^([a-z][a-z0-9+.-]*:|\/|#)/i.test(href)) return href
  const [, file, hash = ''] = href.match(/^([^#?]*)(.*)$/s)
  let target = path.posix.join(path.posix.dirname(page), decodeURI(file)).replace(/\/$/, '')
  // The staged page is index.md, so resolve against its README.md source.
  const onDisk = path.join(ROOT, target.replace(/(^|\/)index\.md$/, '$1README.md'))
  if (target.startsWith('..') || !fs.existsSync(onDisk)) {
    throw new Error(`${page}: broken link to ${href}`)
  }
  const isDirectory = fs.statSync(onDisk).isDirectory()
  if (!inBook(target)) {
    return `${REPO_URL}/${isDirectory ? 'tree' : 'blob'}/${BRANCH}/${encodeURI(target)}${hash}`
  }
  if (isDirectory) return `${file.replace(/\/?$/, '/')}index.md${hash}`
  return `${file.replace(/(^|\/)README\.md$/, '$1index.md')}${hash}`
}

export function frilai(md) {
  md.core.ruler.push('frilai-links', (state) => {
    const page = state.env.relativePath
    if (!page || !inBook(page)) return
    for (const block of state.tokens) {
      for (const token of block.children ?? []) {
        if (token.type === 'link_open') token.attrSet('href', rewrite(token.attrGet('href'), page))
      }
    }
  })

  // > **Definition: term** followed by text on the next line: give the label
  // its own line instead of joining the two with a space.
  md.core.ruler.push('frilai-labels', ({ tokens }) => {
    tokens.forEach((token, i) => {
      if (token.type !== 'inline' || tokens[i - 2]?.type !== 'blockquote_open') return
      if (!/^\*\*(?:(?!\*\*).)+\*\*[ \t]*\n/.test(token.content)) return
      const newline = token.children.find((child) => child.type === 'softbreak')
      if (newline) Object.assign(newline, { type: 'hardbreak', tag: 'br' })
    })
  })

  // Vue would evaluate {{ }} written in prose or inline code.
  const code = md.renderer.rules.code_inline
  md.renderer.rules.code_inline = (tokens, i, ...rest) => {
    tokens[i].attrSet('v-pre', '')
    return code(tokens, i, ...rest)
  }
  const text = md.renderer.rules.text
  md.renderer.rules.text = (...args) => text(...args).replaceAll('{{', '&#123;&#123;')

  const fence = md.renderer.rules.fence
  md.renderer.rules.fence = (tokens, i, options, env, self) => {
    const token = tokens[i]
    if (token.info.trim() !== 'mermaid') return fence(tokens, i, options, env, self)
    return `<Mermaid source="${encodeURIComponent(token.content)}" />\n`
  }
}
