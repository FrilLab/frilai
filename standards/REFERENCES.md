# Reference standard

## Source types (in order of preference)

| Tier | Type | Rule |
|---|---|---|
| A | Peer-reviewed papers | DOI or the venue's stable URL |
| B | Textbooks and monographs, including authors' official free editions | Edition and section or page |
| C | Official specifications and documentation | Version-pinned URL |
| D | Preprints | Labeled "preprint"; cite the published version if there is one and keep the preprint ID |
| E | Official model cards, dataset cards, license texts | Publisher's own page, with access date |
| F | Organizational technical reports | Attribute ("X reports…"); not enough alone for a general claim |
| G | Blogs, talks, forum posts | Only to attribute opinions or history, or when it is the authors' primary source. Never the only support for a technical claim |

Not accepted: AI-generated text or summaries, sources without an identifiable author or publisher, content farms, and Wikipedia (use it to find sources). Prefer open access. Tag Korean-language sources `[ko]`.

## Format

- In text: author–year, for example "(Vaswani et al., 2017)". No footnotes, because they render below the last section.
- List: alphabetical. Every entry has **Supports** (claim and locator). Record who checked it, when and against what in the pull request description, not in the chapter.
- Cite every entry at least once in the text, in both languages.
- Prefer `https`. For a web page without a DOI, give the access date and an archived snapshot.
- When a DOI is paywalled or behind a login, pair it with the publisher's open-access URL or an authoritative facsimile scan (for example an Internet Archive scan of the journal issue), not a third-party transcription.
- The list is identical in both languages; only the Supports text is translated.

```markdown
- Vaswani, A., Shazeer, N., Parmar, N., et al. (2017). Attention is all you need. *Advances in Neural Information Processing Systems 30*. arXiv:1706.03762v7. https://proceedings.neurips.cc/paper_files/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html · https://arxiv.org/abs/1706.03762v7
  - Supports: definition of scaled dot-product attention (Sec. 3.2.1, Eq. 1).
```

## Checking a reference

1. **Retrieve the source itself.** An abstract, a summary or memory is not enough.
2. **Match the metadata** (title, authors, venue, year, version) with the publisher, DOI record or arXiv. A DOI that resolves can still point to an unrelated paper.
3. **Find the passage**, equation, table or figure and record the locator.
4. **Check the fit:** same scope, conditions and numbers, and our wording no stronger than the source's. Paraphrase. Check quotations word for word, with a locator.
5. **Check for corrections and retractions** on the publisher record and, where applicable, [Crossref's Retraction Watch data](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/).
6. **Write numbers and benchmarks** as "reported by" the source, with the setup. Our own reproductions are *Observations* backed by [code in the chapter](REPRODUCIBILITY.md#code-in-chapters-and-ci).
7. **Re-check independently:** the reviewer checks every new or changed reference ([Review](REVIEW.md)).

If a source does not support the claim, first fix or remove the citation. Only then may the claim be replaced, removed, or labeled *Unverified claim*. *Open question* is for questions the field has not settled, supported by sources that show the disagreement; it is not a fallback for a failed citation. A fabricated citation, URL, DOI, quote or result is grounds for rejecting the pull request. AI contributors also follow [AGENTS.md](../AGENTS.md).

## Link rot

- Prefer DOI, arXiv ID or ISBN to plain URLs.
- Cite the version you checked (for example an arXiv `vN`, or a numbered Unicode annex revision, not "latest").
- For pages without a persistent ID, record the access date and an archived snapshot link.
- Pin documentation links to a version.
- CI checks relative links and anchors only. Check external links by hand ([Review](REVIEW.md)).
- If a link dies, use the snapshot or a successor URL. Otherwise keep the citation, mark it `(link unavailable, checked YYYY-MM-DD)` and open an issue.
