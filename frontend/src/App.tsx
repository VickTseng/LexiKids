import { useState, useEffect, useCallback } from 'react'
import { fetchCharacter } from './api/client'
import type { CharacterData } from './types/character'
import './App.css'

function App() {
  const [input, setInput] = useState('')
  const [data, setData] = useState<CharacterData | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  const load = useCallback(async (word: string = '') => {
    setLoading(true)
    setError(null)
    try {
      const result = await fetchCharacter(word)
      setData(result)
    } catch (e) {
      setError(e instanceof Error ? e.message : '載入失敗')
      setData(null)
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    load()
  }, [load])

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault()
    load(input)
  }

  const handleSpeak = () => {
    if (!data?.word) return
    if ('speechSynthesis' in window) {
      const u = new SpeechSynthesisUtterance(data.word + '。' + data.teacher_tip)
      u.lang = 'zh-TW'
      u.rate = 0.9
      window.speechSynthesis.cancel()
      window.speechSynthesis.speak(u)
    }
  }

  return (
    <div className="app">
      {/* 頂部搜尋欄 */}
      <header className="search-bar card">
        <form onSubmit={handleSearch} className="search-form">
          <span className="search-icon">🔍</span>
          <input
            type="text"
            className="search-input"
            placeholder="輸入想學的生字..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
          />
          <button type="submit" className="btn btn-primary search-btn">
            學習去！
          </button>
        </form>
      </header>

      {error && (
        <div className="error-card card">
          {error}
        </div>
      )}

      {loading && (
        <div className="loading card">載入中...</div>
      )}

      {!loading && data && (
        <>
          {/* 今日生字 */}
          <section className="today-card card card-lg">
            <span className="today-badge">⭐ 今日生字</span>
            <h1 className="today-word">【 {data.word} 】</h1>
            <p className="today-pinyin">( {data.pinyin} )</p>
          </section>

          {/* 插畫區 + 老師說 */}
          <section className="middle-row">
            <div className="illustration-card card-lg">
              <div className="img-wrap">
                <img src={data.image_url} alt={data.word} />
              </div>
              <span className="img-caption">(Pixabay圖)</span>
            </div>
            <div className="teacher-card card card-lg">
              <h2 className="teacher-title">💡 老師說：</h2>
              <p className="teacher-tip">{data.teacher_tip}</p>
            </div>
          </section>

          {/* 我會造句 */}
          <section className="sentences-card card card-lg">
            <h2 className="sentences-title">📝 我會造句：</h2>
            <ol className="sentences-list">
              {data.sentences.map((s, i) => (
                <li key={i}>{s}</li>
              ))}
            </ol>
          </section>

          {/* 操作按鈕 */}
          <section className="actions">
            <button type="button" className="btn btn-secondary" onClick={handleSpeak}>
              🔊 唸給我聽
            </button>
            <button type="button" className="btn btn-outline">
              ❤️ 加入生字本
            </button>
            <button type="button" className="btn btn-outline">
              🎨 我要畫圖
            </button>
          </section>
        </>
      )}
    </div>
  )
}

export default App
