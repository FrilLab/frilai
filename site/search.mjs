// VitePress serializes these functions into the client, so each must be
// self-contained.

export function queryTokens(text) {
  return text.normalize('NFC').split(/[\n\r\p{Z}\p{P}]+/u).filter(Boolean)
}

// Korean compounds are written with or without spaces (경사 하강법, 경사하강법).
// Neighbouring Hangul words are also indexed joined, in twos and threes, so an
// unspaced query finds spaced text. Every Hangul word is indexed from each
// later syllable too, so prefix search finds 하강 inside 경사하강법.
export function indexTokens(text) {
  const hangul = /\p{Script=Hangul}/u
  const tokens = []
  // Words are never joined across punctuation or a line break.
  for (const phrase of text.normalize('NFC').split(/[\n\r\p{P}]+/u)) {
    const words = phrase.split(/\p{Z}+/u).filter(Boolean)
    words.forEach((word, i) => {
      tokens.push(word)
      for (let j = 1; j < word.length - 1; j++) {
        if (hangul.test(word[j])) tokens.push(word.slice(j))
      }
      let joined = word
      for (const next of words.slice(i + 1, i + 3)) {
        if (!hangul.test(joined) || !hangul.test(next)) break
        joined += next
        tokens.push(joined)
      }
    })
  }
  return tokens
}
