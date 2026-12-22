// VitePress serializes these functions into the client, so each must be
// self-contained.

export function queryTokens(text) {
  return text.normalize('NFC').split(/[\n\r\p{Z}\p{P}]+/u).filter(Boolean)
}

// Korean compounds are often written without spaces (경사하강법), so every
// Hangul word is also indexed from each later syllable; prefix search then
// finds 하강 inside it.
export function indexTokens(text) {
  return text
    .normalize('NFC')
    .split(/[\n\r\p{Z}\p{P}]+/u)
    .filter(Boolean)
    .flatMap((word) => {
      const tokens = [word]
      for (let i = 1; i < word.length - 1; i++) {
        if (/\p{Script=Hangul}/u.test(word[i])) tokens.push(word.slice(i))
      }
      return tokens
    })
}
