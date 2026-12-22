// Copies the learner content (ko/, en/) into site/.src/ for VitePress.
// README.md becomes index.md, the name VitePress serves for a directory.
import fs from 'node:fs'
import path from 'node:path'
import { ROOT, STAGE, LANGS } from './paths.mjs'

function files(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const full = path.join(dir, entry.name)
    if (entry.name.startsWith('.')) return []
    return entry.isDirectory() ? files(full) : [full]
  })
}

// Every page needs a counterpart, or the language switcher leads nowhere.
const trees = LANGS.map((lang) =>
  files(path.join(ROOT, lang))
    .filter((f) => f.endsWith('.md'))
    .map((f) => path.relative(path.join(ROOT, lang), f))
)
const unpaired = trees.flatMap((tree, i) =>
  tree.filter((f) => !trees[1 - i].includes(f)).map((f) => `${LANGS[i]}/${f}`)
)
if (unpaired.length) {
  console.error(`Pages without a counterpart in the other language:\n${unpaired.join('\n')}`)
  process.exit(1)
}

fs.rmSync(STAGE, { recursive: true, force: true })
for (const lang of LANGS) {
  for (const source of files(path.join(ROOT, lang))) {
    const relative = path.relative(ROOT, source).replace(/(^|\/)README\.md$/, '$1index.md')
    const target = path.join(STAGE, relative)
    fs.mkdirSync(path.dirname(target), { recursive: true })
    fs.copyFileSync(source, target)
  }
}
fs.copyFileSync(path.join(ROOT, 'site/landing.md'), path.join(STAGE, 'index.md'))
