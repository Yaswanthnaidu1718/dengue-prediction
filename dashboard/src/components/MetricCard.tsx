import './MetricCard.css'

interface MetricCardProps {
  title: string
  value: string | number
  unit?: string
  icon: string
  trend?: string
  color: 'blue' | 'purple' | 'orange' | 'green'
}

export default function MetricCard({ 
  title, 
  value, 
  unit, 
  icon, 
  trend,
  color 
}: MetricCardProps) {
  return (
    <div className={`metric-card metric-${color}`}>
      <div className="metric-icon">{icon}</div>
      <div className="metric-content">
        <h3>{title}</h3>
        <div className="metric-value">
          <span className="value">{value}</span>
          {unit && <span className="unit">{unit}</span>}
        </div>
        {trend && <span className="trend">{trend}</span>}
      </div>
    </div>
  )
}
