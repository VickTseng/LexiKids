import type { CharacterData } from '../types/character'

const API_BASE = '/api'

export async function fetchCharacter(word: string): Promise<CharacterData> {
  const q = word.trim() ? `?word=${encodeURIComponent(word.trim())}` : ''
  const res = await fetch(`${API_BASE}/character${q}`)
  if (!res.ok) {
    const err = await res.json().catch(() => ({}))
    throw new Error(err.detail ?? `無法取得生字資料（${res.status}）`)
  }
  return res.json()
}
