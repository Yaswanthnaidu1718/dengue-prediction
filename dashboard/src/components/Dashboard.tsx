import { useEffect, useState } from 'react'
import './Dashboard.css'
import MetricCard from './MetricCard.tsx'
import GradientCard from './GradientCard.tsx'

export default function Dashboard() {
  const [loading, setLoading] = useState(true)
  const [metrics] = useState({
    avgCases: 156,
    peakWeek: 43,
    riskLevel: 'MEDIUM',
    trend: '+12%',
  })

  useEffect(() => {
    // Simulate data fetch
    setTimeout(() => setLoading(false), 800)
  }, [])

  if (loading) {
    return (
      <div className="dashboard-container">
        <div className="loader">
          <div className="spinner"></div>
          <p>Loading dashboard...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="dashboard-container">
      <h2 className="section-title">📊 Real-Time Overview</h2>
      
      <div className="metrics-grid">
        <MetricCard
          title="Average Cases/Week"
          value={metrics.avgCases}
          unit="cases"
          icon="📉"
          trend={metrics.trend}
          color="blue"
        />
        <MetricCard
          title="Peak Week"
          value={metrics.peakWeek}
          unit="week"
          icon="📊"
          color="purple"
        />
        <MetricCard
          title="Current Risk Level"
          value={metrics.riskLevel}
          icon="⚠️"
          color="orange"
        />
        <MetricCard
          title="Model Accuracy"
          value="99.5%"
          icon="✅"
          color="green"
        />
      </div>

      <div className="dashboard-grid">
        <GradientCard
          title="🔴 High Risk Threshold"
          value="≥30 cases/week"
          description="When predicted cases exceed this, alert level is HIGH"
          bgGradient="linear-gradient(135deg, #e74c3c, #c0392b)"
        />
        <GradientCard
          title="🟠 Medium Risk Threshold"
          value="10-29 cases/week"
          description="Moderate case load requires monitoring"
          bgGradient="linear-gradient(135deg, #f39c12, #e67e22)"
        />
        <GradientCard
          title="🟢 Low Risk Threshold"
          value="<10 cases/week"
          description="Manageable case count, normal operations"
          bgGradient="linear-gradient(135deg, #27ae60, #229954)"
        />
      </div>

      <div className="info-section">
        <div className="info-card">
          <h3>📈 About This System</h3>
          <p>
            This dengue forecasting dashboard uses an Optuna-tuned XGBoost model trained on historical 
            epidemiological and weather data from San Juan, Puerto Rico. The model captures temporal 
            dependencies through lagged features and seasonal patterns via sinusoidal encoding.
          </p>
        </div>
        <div className="info-card">
          <h3>🌡️ Features Used</h3>
          <ul>
            <li>Air temperature & humidity</li>
            <li>Station temperature & precipitation</li>
            <li>Lagged weather signals (1-3 weeks)</li>
            <li>Previous case counts</li>
            <li>Seasonal week encoding</li>
          </ul>
        </div>
      </div>
    </div>
  )
}
