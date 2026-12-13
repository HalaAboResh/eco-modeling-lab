
import { useState, useEffect, useRef } from 'react'
import './App.css'

const API_URL = import.meta.env.DEV
  ? 'http://127.0.0.1:8000'
  : ''

const suggestions = [
  'What is anomaly detection?',
  'What are the effects of high indoor humidity?',
  'How does DeepLog detect system failures?',
  'How does RAG work?',
  'מהו זיהוי חריגות בנתונים?',
  'כיצד לחות גבוהה משפיעה על סביבת המעבדה?'
]

function App() {
  const [question, setQuestion] = useState('')
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [elapsed, setElapsed] = useState(0)

  const messagesEndRef = useRef(null)

  // Automatically scroll to the latest message
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({
      behavior: 'smooth',
      block: 'end'
    })
  }, [messages, loading])

  // Display elapsed waiting time
  useEffect(() => {
    if (!loading) return

    const start = Date.now()

    const timer = setInterval(() => {
      setElapsed(
        Math.floor((Date.now() - start) / 1000)
      )
    }, 1000)

    return () => clearInterval(timer)
  }, [loading])

  async function sendQuestion(event) {
    event.preventDefault()

    const currentQuestion = question.trim()

    if (!currentQuestion || loading) return

    setMessages(previous => [
      ...previous,
      {
        role: 'user',
        text: currentQuestion
      }
    ])

    setQuestion('')
    setElapsed(0)
    setLoading(true)
    setError('')

    try {
      const response = await fetch(`${API_URL}/ask`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          question: currentQuestion
        })
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(
          typeof data.detail === 'string'
            ? data.detail
            : 'The server could not answer.'
        )
      }

      setMessages(previous => [
        ...previous,
        {
          role: 'assistant',
          text: data.answer,
          sources: data.sources || [],
          responseTime: data.response_time
        }
      ])

    } catch (err) {
      setError(err.message || 'Connection failed.')
      setQuestion(currentQuestion)

    } finally {
      setLoading(false)
    }
  }

  function newChat() {
    setMessages([])
    setQuestion('')
    setError('')
    setElapsed(0)
  }

  function getPaperUrl(source) {
    return (
      `${API_URL}/papers/` +
      `${encodeURIComponent(source.source)}` +
      `#page=${source.page}`
    )
  }

  return (
    <div className="app">

      <aside className="sidebar">

        <div className="brand">
          <span className="logo">🌿</span>
          <div>
            <h2>LabBiome</h2>
            <small>D106 Laboratory</small>
          </div>
        </div>

        <p className="menu-title">WORKSPACE</p>

        <div className="nav-item">
          🌡️ Environment
          <small>Coming soon</small>
        </div>

        <div className="nav-item">
          🤖 Robot Control
          <small>Coming soon</small>
        </div>

        <div className="nav-item">
          ⚙️ Maintenance
          <small>Coming soon</small>
        </div>

        <div className="nav-item active">
          📚 Research AI
        </div>

        <div className="system-status">
          <span className="status-dot"></span>
          Local AI System
        </div>

      </aside>

      <main className="main-content">

        <header className="header">

          <div>
            <p className="eyebrow">
              LABBIOME / RESEARCH
            </p>

            <h1>Research Assistant</h1>

            <p>
              Explore scientific knowledge using local AI.
            </p>
          </div>

          <button
            className="new-chat"
            disabled={loading}
            onClick={newChat}
          >
            + New Chat
          </button>

        </header>

        <div className="stats">

          <div className="stat-card">
            <span>📚</span>
            <h2>5</h2>
            <p>Academic PDFs</p>
          </div>

          <div className="stat-card">
            <span>🧠</span>
            <h2>Qwen</h2>
            <p>Local Language Model</p>
          </div>

          <div className="stat-card">
            <span>🔒</span>
            <h2>Local</h2>
            <p>Data Processing</p>
          </div>

        </div>

        <section className="chat-panel">

          <div className="chat-messages">

            {messages.length === 0 && (
              <div className="welcome">

                <div className="welcome-icon">
                  🌱
                </div>

                <h2>How can I help you today?</h2>

                <p>
                  Ask questions based on our academic
                  knowledge base.
                </p>

                <div className="suggestions">

                  {suggestions.map(item => (
                    <button
                      key={item}
                      dir="auto"
                      onClick={() => setQuestion(item)}
                    >
                      {item}
                    </button>
                  ))}

                </div>

              </div>
            )}

            {messages.map((message, index) => (
              <div
                key={index}
                className={`message ${message.role}`}
              >

                <div className="message-header">

                  <div className="message-label">
                    {message.role === 'user'
                      ? 'You'
                      : '🌿 LabBiome AI'}
                  </div>

                  {message.responseTime != null && (
                    <span className="response-time">
                      ⏱ {message.responseTime} sec
                    </span>
                  )}

                </div>

                <p dir="auto">
                  {message.text}
                </p>

                {message.sources?.length > 0 && (
                  <div className="sources">

                    <h4>Retrieved Academic Sources</h4>

                    {message.sources.map((source, i) => (
                      <div
                        className="academic-source"
                        key={i}
                      >

                        <div className="source-top">

                          <span className="source-number">
                            {i + 1}
                          </span>

                          <div className="source-info">

                            <h3>
                              {source.title || source.source}
                            </h3>

                            <p className="source-authors">
                              {source.authors || 'Unknown authors'}
                            </p>

                            <div className="source-meta">

                              {source.year && (
                                <span>{source.year}</span>
                              )}

                              <span>
                                PDF Page {source.page}
                              </span>

                            </div>

                          </div>

                        </div>

                        <div className="source-actions">

                          <a
                            href={getPaperUrl(source)}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="pdf-link"
                          >
                            📄 View original PDF ↗
                          </a>

                        </div>

                        <details className="source-excerpt">

                          <summary>
                            Show retrieved text
                          </summary>

                          <p dir="auto">
                            {source.text}
                          </p>

                        </details>

                      </div>
                    ))}

                  </div>
                )}

              </div>
            ))}

            {loading && (
              <div
                className="message assistant"
                role="status"
              >

                <div className="message-label">
                  🌿 LabBiome AI
                </div>

                <div className="loading-container">
                  <span className="spinner"></span>

                  <div>
                    <p>
                      Processing your question...
                    </p>

                    <small>
                      Elapsed time: {elapsed} seconds
                    </small>
                  </div>
                </div>

              </div>
            )}

            {error && (
              <div className="error" role="alert">
                ⚠ {error}
              </div>
            )}

            <div ref={messagesEndRef}></div>

          </div>

          <form
            className="question-form"
            onSubmit={sendQuestion}
          >

            <input
              dir="auto"
              value={question}
              onChange={e => setQuestion(e.target.value)}
              placeholder="Ask a scientific question..."
              disabled={loading}
              aria-label="Research question"
            />

            <button
              type="submit"
              disabled={loading || !question.trim()}
            >
              {loading ? 'Processing...' : 'Send ↑'}
            </button>

          </form>

          <p className="disclaimer">
            AI-generated answers should be verified
            against the original academic sources.
          </p>

        </section>

      </main>

    </div>
  )
}

export default App
