// Builds each language's sidebar from the files and their H1 titles.
// Reading order follows the chapter tables in CURRICULUM.md.
import fs from 'node:fs'
import path from 'node:path'
import { ROOT } from './paths.mjs'

const read = (file) => fs.readFileSync(path.join(ROOT, file), 'utf8')

function title(file) {
  const heading = read(file).match(/^# +(.+?) *$/m)
  if (!heading) throw new Error(`${file}: no level-1 heading to use as its title`)
  return heading[1].replace(/`/g, '')
}

// "05-02" -> position of its row in CURRICULUM.md
const order = new Map(
  [...read('CURRICULUM.md').matchAll(/^\| *(\d\d-\d\d) *\|/gm)].map((m, i) => [m[1], i])
)

export function sidebar(lang) {
  const tree = path.join(ROOT, lang)
  const parts = fs
    .readdirSync(tree, { withFileTypes: true })
    .filter((e) => e.isDirectory())
    .map((e) => e.name)
    .sort()

  const contents = { text: lang === 'ko' ? '목차' : 'Contents', link: `/${lang}/` }

  return [
    contents,
    ...parts.map((part) => {
      const number = part.slice(0, 2)
      const chapters = fs
        .readdirSync(path.join(tree, part))
        .filter((f) => f.endsWith('.md') && f !== 'README.md')
        .map((f) => {
          const id = /^\d\d-/.test(f) ? `${number}-${f.slice(0, 2)}` : ''
          return { file: f, id, rank: order.get(id) ?? Infinity }
        })
        .sort((a, b) => a.rank - b.rank || a.file.localeCompare(b.file))
        .map(({ file, id }) => ({
          text: `${id} ${title(`${lang}/${part}/${file}`)}`.trim(),
          link: `/${lang}/${part}/${file.replace(/\.md$/, '')}`
        }))
      const index = `${lang}/${part}/README.md`
      const hasIndex = fs.existsSync(path.join(ROOT, index))
      return {
        text: hasIndex ? title(index) : part,
        ...(hasIndex && { link: `/${lang}/${part}/` }),
        collapsed: false,
        items: chapters
      }
    })
  ]
}
