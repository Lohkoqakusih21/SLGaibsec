import { useState } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  const [selectedFile, setSelectedFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)

  const handleFileChange = (e) => {
    setSelectedFile(e.target.files[0])
    setResult(null)
  }

  const handleAnalyze = async () => {
    if (!selectedFile) return

    const formData = new FormData()
    formData.append('file', selectedFile)

    setLoading(true)
    try {
      const response = await axios.post('http://localhost:8000/upload', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      })
      setResult(response.data)
    } catch (error) {
      alert('Error connecting to GaibSec backend. Make sure it is running on port 8000.')
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="container">
      <div className="header">
        <div className="logo">
          <h1>⚡ GaibSec</h1>
          <div className="tagline">Unseen Threats · Intelligent Defense</div>
        </div>
        <div style={{ opacity: 0.6 }}>AI-Powered Cyber Detection</div>
      </div>

      <div className="upload-area">
        <div className="upload-icon">📁</div>
        <p style={{ fontSize: '1.1rem' }}>Upload system log or security event file</p>
        <p style={{ fontSize: '0.9rem', opacity: 0.6 }}>.txt, .log, .json</p>
        
        <input type="file" id="fileInput" onChange={handleFileChange} accept=".txt,.log,.json,.csv" />
        <label htmlFor="fileInput" className="upload-label">
          Choose File
        </label>
        
        {selectedFile && (
          <div className="file-name">
            📄 {selectedFile.name}
          </div>
        )}

        <div>
          <button 
            className="analyze-btn" 
            onClick={handleAnalyze} 
            disabled={!selectedFile || loading}
          >
            {loading ? '🔄 Analyzing unseen threats...' : '🔍 Analyze with GaibSec AI'}
          </button>
        </div>
      </div>

      {result && (
        <div className="result-card">
          <div style={{ display: 'flex', alignItems: 'center', gap: '20px', flexWrap: 'wrap', marginBottom: '20px' }}>
            <h2 style={{ margin: 0 }}>🧠 Analysis Result</h2>
            <span className={`threat-badge threat-${result.threat_level}`}>
              {result.threat_level} · {result.threat_type}
            </span>
            <span style={{ marginLeft: 'auto', opacity: 0.8 }}>
              Confidence: {(result.confidence * 100).toFixed(0)}%
            </span>
          </div>

          <div>
            <h3>🔎 Detected Patterns</h3>
            {result.detected_patterns.length > 0 ? (
              <ul className="pattern-list">
                {result.detected_patterns.map((p, i) => <li key={i}>⚡ {p}</li>)}
              </ul>
            ) : (
              <p>No explicit threat patterns detected.</p>
            )}
          </div>

          <div className="recommendation-box">
            <h3>🛡️ AI Recommendation</h3>
            <p style={{ fontSize: '1.2rem', lineHeight: '1.6' }}>{result.recommendation}</p>
          </div>

          <div>
            <h3>📋 Log Preview</h3>
            <div className="log-preview">{result.raw_log_preview}</div>
          </div>
        </div>
      )}
    </div>
  )
}

export default App