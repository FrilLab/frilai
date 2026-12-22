# The website

`ko/` and `en/` are published to <https://frillab.github.io/frilai/> with
[VitePress](https://vitepress.dev/). Chapters are not edited for the site, and
nothing generated is committed.

## Build locally

Needs Node.js 24 or later.

```sh
cd site
npm ci --ignore-scripts
npm run build     # stage, build, check every internal link and anchor, clean up
npm run preview   # serves http://localhost:4173/frilai/
```

`npm run dev` reloads on changes to files in `site/`. After editing a chapter,
run `npm run stage` to copy it again. Delete `.src/` when you finish, or
`tools/check_book.py` reports the copies as broken links.

## What happens in a build

| File | Does |
|---|---|
| `stage.mjs` | Copies `ko/` and `en/` into `.src/`, renaming `README.md` to `index.md`. Fails if a page has no counterpart in the other language |
| `nav.mjs` | Builds the sidebar and previous/next from the files and their `#` titles, ordered by the tables in `CURRICULUM.md`. A new chapter needs no change here |
| `markdown.mjs` | Keeps links between chapters as page links, sends other links to the file on GitHub, renders `mermaid` fences, puts the bold label of a definition or notice on its own line |
| `search.mjs` | Lets search find a Korean word inside a compound |
| `check-links.mjs` | Fails on a broken internal link or `#anchor` |

Math is rendered to SVG during the build by MathJax; Mermaid runs in the
browser. Both are bundled from the versions in `package-lock.json`, so pages
load nothing from other hosts.

## Why VitePress

The chapters are written for github.com. VitePress parses Markdown with
markdown-it, which follows CommonMark as GitHub does; Python-Markdown flattened
the two-space nested lists and merged adjacent blockquotes in the pilot
chapters. Material for MkDocs is also in
[maintenance mode](https://squidfunk.github.io/mkdocs-material/blog/2025/11/05/zensical/),
and its successor was still at 0.1 when this was chosen (December 2026).

## Dependencies

`package.json` pins the direct dependencies and `package-lock.json` the rest.
The `overrides` entries replace transitive versions that `npm audit` reports,
so re-run `npm audit` and a build after changing any version. Actions in
`.github/workflows/pages.yml` are pinned to commit SHAs.

## Publishing

The workflow builds every pull request and deploys from `main`. The repository
setting **Settings → Pages → Source** must be **GitHub Actions**.
