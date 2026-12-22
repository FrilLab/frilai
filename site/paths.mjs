import { fileURLToPath } from 'node:url'

export const ROOT = fileURLToPath(new URL('..', import.meta.url))
export const STAGE = fileURLToPath(new URL('./.src', import.meta.url))
export const LANGS = ['ko', 'en']
export const BASE = '/frilai/'
export const REPO_URL = 'https://github.com/FrilLab/frilai'
export const BRANCH = 'main'
