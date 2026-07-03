import { useState } from 'react'
import { queryApi } from '../services/api'

function Chat({ selectedFiling }) {
  const [messages, setMessages] = useState([])
  const [inputText, setInputText] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [expandedEvidence, setExpandedEvidence] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!inputText.trim() || !selectedFiling) return

    const userMessage = { role: 'user', content: inputText }
    setMessages((prev) => [...prev, userMessage])
    setInputText('')
    setIsLoading(true)

    try {
      const response = await queryApi.submitQuery({
        query_text: inputText,
        filing_id: selectedFiling.id,
      })

      const assistantMessage = {
        role: 'assistant',
        content: response.data.answer,
        confidence: response.data.confidence,
        verification: response.data.verification_status,
        evidence: response.data.evidence,
        citations: response.data.citations,
      }
      setMessages((prev) => [...prev, assistantMessage])
    } catch (error) {
      console.error('Error submitting query:', error)
      const errorMessage = {
        role: 'assistant',
        content: 'Sorry, there was an error processing your query.',
      }
      setMessages((prev) => [...prev, errorMessage])
    } finally {
      setIsLoading(false)
    }
  }

  const toggleEvidence = (index) => {
    setExpandedEvidence(expandedEvidence === index ? null : index)
  }

  return (
    <div className="flex flex-col h-full">
      <div className="flex-1 overflow-y-auto p-6 space-y-6">
        {messages.length === 0 ? (
          <div className="flex flex-col items-center justify-center h-full text-gray-500">
            <h2 className="text-xl font-semibold text-gray-700 mb-2">
              {selectedFiling ? 'Ask a question about this filing' : 'Select a filing to get started'}
            </h2>
            <p className="text-sm">
              {selectedFiling ? 'You can ask questions about the content, financials, or risks.' : 'Choose a company and filing from the sidebar.'}
            </p>
          </div>
        ) : (
          messages.map((msg, idx) => (
            <div key={idx} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
              <div
                className={`max-w-3xl w-full px-4 py-3 rounded-lg ${
                  msg.role === 'user'
                    ? 'bg-primary text-white ml-auto'
                    : 'bg-white border border-gray-200'
                }`}
              >
                <p className="whitespace-pre-wrap">{msg.content}</p>
                {msg.confidence && (
                  <div className="mt-2 flex items-center gap-4 text-xs">
                    <span className={`px-2 py-1 rounded-full ${
                      msg.confidence >= 0.7 ? 'bg-green-100 text-green-800' :
                      msg.confidence >= 0.4 ? 'bg-yellow-100 text-yellow-800' :
                      'bg-red-100 text-red-800'
                    }`}>
                      Confidence: {Math.round(msg.confidence * 100)}%
                    </span>
                    <span className={`px-2 py-1 rounded-full ${
                      msg.verification === 'Verified' ? 'bg-green-100 text-green-800' :
                      msg.verification === 'Partially Verified' ? 'bg-yellow-100 text-yellow-800' :
                      'bg-gray-100 text-gray-800'
                    }`}>
                      {msg.verification || 'Unverified'}
                    </span>
                  </div>
                )}
                {msg.evidence && msg.evidence.length > 0 && (
                  <div className="mt-3">
                    <button
                      onClick={() => toggleEvidence(idx)}
                      className="text-sm text-primary hover:text-blue-700 font-medium flex items-center gap-1"
                    >
                      {expandedEvidence === idx ? '▼ Hide Evidence' : '▶ Show Evidence'} ({msg.evidence.length})
                    </button>
                    {expandedEvidence === idx && (
                      <div className="mt-2 space-y-2">
                        {msg.evidence.map((ev, evIdx) => (
                          <div key={evIdx} className="p-3 bg-gray-50 rounded-lg border border-gray-200">
                            <div className="flex justify-between items-center mb-2">
                              <span className="text-xs text-gray-500 font-medium">
                                {ev.type?.toUpperCase() || 'TEXT'} • Score: {ev.score?.toFixed(3) || '0.000'}
                              </span>
                              {ev.page_number && (
                                <span className="text-xs text-gray-500">Page {ev.page_number}</span>
                              )}
                            </div>
                            <p className="text-sm text-gray-800">{ev.content}</p>
                            {ev.source && (
                              <p className="text-xs text-gray-500 mt-1">{ev.source}</p>
                            )}
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                )}
              </div>
            </div>
          ))
        )}
        {isLoading && (
          <div className="flex justify-start">
            <div className="bg-white border border-gray-200 px-4 py-3 rounded-lg">
              <div className="flex gap-2">
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
              </div>
            </div>
          </div>
        )}
      </div>

      <div className="p-6 border-t border-gray-200 bg-white">
        <form onSubmit={handleSubmit} className="flex gap-3">
          <input
            type="text"
            value={inputText}
            onChange={(e) => setInputText(e.target.value)}
            disabled={!selectedFiling || isLoading}
            placeholder={selectedFiling ? 'Ask a question...' : 'Select a filing first'}
            className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent disabled:opacity-50"
          />
          <button
            type="submit"
            disabled={!selectedFiling || !inputText.trim() || isLoading}
            className="px-6 py-2 bg-primary text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
          >
            Send
          </button>
        </form>
      </div>
    </div>
  )
}

export default Chat
