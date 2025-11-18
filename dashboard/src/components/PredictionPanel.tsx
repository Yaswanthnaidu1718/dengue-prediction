import { useState } from 'react'
import './PredictionPanel.css'
import RiskBox from './RiskBox.tsx'
import { predictManual, predictWeather } from '../api/client'

interface PredictionResult {
  cases: number
  risk: 'LOW' | 'MEDIUM' | 'HIGH'
}

export default function PredictionPanel() {
  const [mode, setMode] = useState<'manual' | 'realtime' | 'batch'>('manual')
  const [prediction, setPrediction] = useState<PredictionResult | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [csvFile, setCsvFile] = useState<File | null>(null)
  const [batchSubmissions, setBatchSubmissions] = useState<any[]>([])

  // Manual prediction
  const [formData, setFormData] = useState({
    year: 2025,
    week: 20,
    tempK: 302,
    humidity: 20,
    stationTemp: 28,
    rainfall: 50,
  })

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target
    setFormData(prev => ({ ...prev, [name]: parseFloat(value) || 0 }))
  }

  const handleManualPredict = async () => {
    setLoading(true)
    setError(null)
    try {
      const result = await predictManual({
        year: formData.year,
        weekofyear: formData.week,
        reanalysis_air_temp_k: formData.tempK,
        reanalysis_specific_humidity_g_per_kg: formData.humidity,
        station_avg_temp_c: formData.stationTemp,
        station_precip_mm: formData.rainfall,
      })
      setPrediction({
        cases: result.predicted_cases,
        risk: result.risk_level
      })
    } catch (err) {
      const msg = err instanceof Error ? err.message : 'Prediction failed'
      setError(msg)
      console.error('Manual prediction error:', err)
    } finally {
      setLoading(false)
    }
  }

  const handleRealtimePredict = async () => {
    setLoading(true)
    setError(null)
    try {
      // Fetch live weather from Open-Meteo API
      const weatherRes = await fetch(
        'https://api.open-meteo.com/v1/forecast?latitude=18.4663&longitude=-66.1057&hourly=temperature_2m,relative_humidity_2m&timezone=auto'
      )
      const weatherData = await weatherRes.json()
      const tempC = weatherData.hourly.temperature_2m[0]
      const humidity = weatherData.hourly.relative_humidity_2m[0]

      const result = await predictWeather({
        temp_celsius: tempC,
        humidity_percent: humidity,
        rainfall_mm: 5.0,
      })

      setPrediction({
        cases: result.predicted_cases,
        risk: result.risk_level
      })
    } catch (err) {
      const msg = err instanceof Error ? err.message : 'Weather prediction failed'
      setError(msg)
      console.error('Weather prediction error:', err)
    } finally {
      setLoading(false)
    }
  }

  const handleBatchUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (file) {
      setCsvFile(file)
    }
  }

  const handleBatchPredict = async () => {
    if (!csvFile) {
      setError('Please select a CSV file first')
      return
    }
    setLoading(true)
    setError(null)
    setBatchSubmissions([])
    try {
      // Parse CSV file
      const text = await csvFile.text()
      const lines = text.trim().split('\n').filter(l => l.trim())
      
      if (lines.length < 2) {
        setError('CSV file must have at least a header and one data row')
        setLoading(false)
        return
      }

      const headers = lines[0].split(',').map(h => h.trim())
      
      // Validate required columns
      const requiredCols = ['year', 'weekofyear', 'reanalysis_air_temp_k', 'reanalysis_specific_humidity_g_per_kg', 'station_avg_temp_c', 'station_precip_mm']
      const missingCols = requiredCols.filter(col => !headers.includes(col))
      if (missingCols.length > 0) {
        setError(`Missing columns: ${missingCols.join(', ')}`)
        setLoading(false)
        return
      }

      // Parse data rows
      const rows = []
      for (let i = 1; i < lines.length; i++) {
        try {
          const values = lines[i].split(',').map(v => v.trim())
          const yearIdx = headers.indexOf('year')
          const weekIdx = headers.indexOf('weekofyear')
          const tempIdx = headers.indexOf('reanalysis_air_temp_k')
          const humIdx = headers.indexOf('reanalysis_specific_humidity_g_per_kg')
          const stTempIdx = headers.indexOf('station_avg_temp_c')
          const rainIdx = headers.indexOf('station_precip_mm')

          // Skip if any required field is missing or invalid
          if (yearIdx === -1 || weekIdx === -1 || tempIdx === -1 || humIdx === -1 || stTempIdx === -1 || rainIdx === -1) {
            continue
          }

          const year = parseInt(values[yearIdx])
          const week = parseInt(values[weekIdx])
          const temp = parseFloat(values[tempIdx])
          const hum = parseFloat(values[humIdx])
          const stTemp = parseFloat(values[stTempIdx])
          const rain = parseFloat(values[rainIdx])

          // Validate parsed values are numbers
          if (isNaN(year) || isNaN(week) || isNaN(temp) || isNaN(hum) || isNaN(stTemp) || isNaN(rain)) {
            console.warn(`Skipping row ${i} due to invalid numeric values`)
            continue
          }

          rows.push({
            year,
            weekofyear: week,
            reanalysis_air_temp_k: temp,
            reanalysis_specific_humidity_g_per_kg: hum,
            station_avg_temp_c: stTemp,
            station_precip_mm: rain
          })
        } catch (parseErr) {
          console.warn(`Skipping row ${i} due to parse error:`, parseErr)
        }
      }

      if (rows.length === 0) {
        setError('No valid data rows found in CSV')
        setLoading(false)
        return
      }

      console.log(`Parsed ${rows.length} rows from CSV, sending to API...`)

      const batchRes = await fetch('http://127.0.0.1:8000/api/predict/batch', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ rows })
      })

      if (!batchRes.ok) {
        const errData = await batchRes.json()
        throw new Error(errData.detail || `API error: ${batchRes.status}`)
      }

      const batchData = await batchRes.json()
      console.log('Batch response:', batchData)
      
      if (batchData.predictions && batchData.predictions.length > 0) {
        // Format as submission file
        const submissions = batchData.predictions.map((pred: any) => ({
          city: 'sj',
          year: pred.year,
          weekofyear: pred.weekofyear,
          total_cases: pred.predicted_cases
        }))

        // Store for preview and download
        setBatchSubmissions(submissions)
        
        // Show first prediction as preview
        const first = batchData.predictions[0]
        setPrediction({
          cases: first.predicted_cases,
          risk: first.risk_level
        })
      }
    } catch (err) {
      const msg = err instanceof Error ? err.message : 'Batch prediction failed'
      setError(msg)
      console.error('Batch prediction error:', err)
    } finally {
      setLoading(false)
    }
  }

  const handleDownloadSubmission = () => {
    if (batchSubmissions.length === 0) return

    // Create CSV content
    const csvContent = [
      'city,year,weekofyear,total_cases',
      ...batchSubmissions.map((s: any) => `${s.city},${s.year},${s.weekofyear},${s.total_cases}`)
    ].join('\n')

    // Download the file
    const blob = new Blob([csvContent], { type: 'text/csv' })
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = `sj_predictions_${new Date().toISOString().split('T')[0]}.csv`
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
    window.URL.revokeObjectURL(url)
  }

  return (
    <div className="prediction-panel">
      <h2 className="section-title">🔮 Make Predictions</h2>

      <div className="mode-selector">
        <button
          className={`mode-btn ${mode === 'manual' ? 'active' : ''}`}
          onClick={() => setMode('manual')}
        >
          ✍️ Manual Input
        </button>
        <button
          className={`mode-btn ${mode === 'realtime' ? 'active' : ''}`}
          onClick={() => setMode('realtime')}
        >
          🌡️ Real-Time Weather
        </button>
        <button
          className={`mode-btn ${mode === 'batch' ? 'active' : ''}`}
          onClick={() => setMode('batch')}
        >
          📤 Batch Upload
        </button>
      </div>

      <div className="prediction-content">
        {/* Manual Input Mode */}
        {mode === 'manual' && (
          <div className="input-section">
            <h3>Enter Weekly Data</h3>
            <div className="form-grid">
              <div className="form-group">
                <label>Year</label>
                <input
                  type="number"
                  name="year"
                  min="1990"
                  max="2050"
                  value={formData.year}
                  onChange={handleInputChange}
                />
              </div>
              <div className="form-group">
                <label>Week of Year</label>
                <input
                  type="number"
                  name="week"
                  min="1"
                  max="52"
                  value={formData.week}
                  onChange={handleInputChange}
                />
              </div>
              <div className="form-group">
                <label>Air Temperature (K)</label>
                <input
                  type="number"
                  name="tempK"
                  min="250"
                  max="330"
                  step="0.1"
                  value={formData.tempK}
                  onChange={handleInputChange}
                />
              </div>
              <div className="form-group">
                <label>Humidity (g/kg)</label>
                <input
                  type="number"
                  name="humidity"
                  min="0"
                  max="30"
                  step="0.1"
                  value={formData.humidity}
                  onChange={handleInputChange}
                />
              </div>
              <div className="form-group">
                <label>Station Temp (°C)</label>
                <input
                  type="number"
                  name="stationTemp"
                  min="5"
                  max="40"
                  step="0.1"
                  value={formData.stationTemp}
                  onChange={handleInputChange}
                />
              </div>
              <div className="form-group">
                <label>Rainfall (mm)</label>
                <input
                  type="number"
                  name="rainfall"
                  min="0"
                  max="200"
                  step="0.1"
                  value={formData.rainfall}
                  onChange={handleInputChange}
                />
              </div>
            </div>
            <button
              className="predict-btn"
              onClick={handleManualPredict}
              disabled={loading}
            >
              {loading ? '🔄 Predicting...' : '🚀 Generate Prediction'}
            </button>
          </div>
        )}

        {/* Real-Time Weather Mode */}
        {mode === 'realtime' && (
          <div className="input-section">
            <h3>Auto-Fetch Current Weather</h3>
            <p className="mode-description">
              This will fetch real-time weather data for San Juan, Puerto Rico and generate a prediction.
            </p>
            <div className="weather-info">
              <div className="weather-item">
                <span>🌡️ Temperature</span>
                <span>Fetching...</span>
              </div>
              <div className="weather-item">
                <span>💧 Humidity</span>
                <span>Fetching...</span>
              </div>
              <div className="weather-item">
                <span>🌧️ Precipitation</span>
                <span>Fetching...</span>
              </div>
            </div>
            <button
              className="predict-btn"
              onClick={handleRealtimePredict}
              disabled={loading}
            >
              {loading ? '🔄 Fetching & Predicting...' : '⚡ Get Real-Time Prediction'}
            </button>
          </div>
        )}

        {/* Batch Upload Mode */}
        {mode === 'batch' && (
          <div className="input-section">
            <h3>Upload CSV for Batch Predictions</h3>
            <p className="mode-description">
              Upload dengue_features_test.csv to get predictions for multiple weeks.
              A submission file will be generated automatically.
            </p>
            <div className="file-upload-area">
              <input
                type="file"
                accept=".csv"
                onChange={handleBatchUpload}
                id="csv-input"
              />
              <label htmlFor="csv-input" className="file-label">
                <span>📁 Choose CSV File</span>
                {csvFile && <span className="file-name">{csvFile.name}</span>}
              </label>
            </div>
            <button
              className="predict-btn"
              onClick={handleBatchPredict}
              disabled={loading || !csvFile}
            >
              {loading ? '🔄 Processing...' : '📊 Predict Batch & Download'}
            </button>
          </div>
        )}

        {/* Results */}
        {(prediction || error || batchSubmissions.length > 0) && !loading && (
          <div className="results-section">
            <h3>📈 Prediction Result</h3>
            {error && <div className="error-message">❌ {error}</div>}
            
            {/* Batch submission table */}
            {batchSubmissions.length > 0 && (
              <div className="submission-preview">
                <div className="submission-header">
                  <h4>📊 Submission Preview ({batchSubmissions.length} rows)</h4>
                  <button
                    className="download-btn"
                    onClick={handleDownloadSubmission}
                  >
                    📥 Download CSV
                  </button>
                </div>
                <div className="submission-table-wrapper">
                  <table className="submission-table">
                    <thead>
                      <tr>
                        <th>City</th>
                        <th>Year</th>
                        <th>Week</th>
                        <th>Predicted Cases</th>
                      </tr>
                    </thead>
                    <tbody>
                      {batchSubmissions.slice(0, 10).map((row: any, idx: number) => (
                        <tr key={idx}>
                          <td>{row.city}</td>
                          <td>{row.year}</td>
                          <td>{row.weekofyear}</td>
                          <td className="cases-cell">{row.total_cases}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                  {batchSubmissions.length > 10 && (
                    <div className="table-note">
                      ... and {batchSubmissions.length - 10} more rows
                    </div>
                  )}
                </div>
              </div>
            )}
            
            {prediction && !batchSubmissions.length && (
              <RiskBox cases={prediction.cases} risk={prediction.risk} />
            )}
            
            <button
              className="reset-btn"
              onClick={() => {
                setPrediction(null)
                setError(null)
                setBatchSubmissions([])
              }}
            >
              ↻ New Prediction
            </button>
          </div>
        )}
      </div>
    </div>
  )
}
