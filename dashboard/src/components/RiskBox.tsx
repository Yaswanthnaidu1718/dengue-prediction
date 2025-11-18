import './RiskBox.css'

interface RiskBoxProps {
  cases: number
  risk: 'LOW' | 'MEDIUM' | 'HIGH'
}

export default function RiskBox({ cases, risk }: RiskBoxProps) {
  let bgColor = '#27ae60'
  let emoji = '🟢'

  if (risk === 'HIGH') {
    bgColor = '#e74c3c'
    emoji = '🔴'
  } else if (risk === 'MEDIUM') {
    bgColor = '#f39c12'
    emoji = '🟠'
  }

  return (
    <div className="risk-box" style={{ background: bgColor }}>
      <div className="risk-emoji">{emoji}</div>
      <div className="risk-text">
        <span className="risk-level">{risk} RISK</span>
        <span className="cases-text">{cases} predicted cases</span>
      </div>
    </div>
  )
}
