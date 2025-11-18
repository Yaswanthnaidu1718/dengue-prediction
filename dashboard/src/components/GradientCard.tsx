import './GradientCard.css'

interface GradientCardProps {
  title: string
  value: string
  description: string
  bgGradient: string
}

export default function GradientCard({ 
  title, 
  value, 
  description, 
  bgGradient 
}: GradientCardProps) {
  return (
    <div className="gradient-card" style={{ background: bgGradient }}>
      <div className="gradient-overlay"></div>
      <div className="gradient-content">
        <h3>{title}</h3>
        <p className="gradient-value">{value}</p>
        <p className="gradient-description">{description}</p>
      </div>
    </div>
  )
}
