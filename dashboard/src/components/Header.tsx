import './Header.css'

export default function Header() {
  return (
    <header className="header">
      <div className="header-container">
        <div className="header-content">
          <div className="logo-section">
            <div className="logo">🦟</div>
            <div className="header-text">
              <h1>Dengue Forecasting System</h1>
              <p>AI-Powered Outbreak Prediction for San Juan, Puerto Rico</p>
            </div>
          </div>
          <div className="model-info">
            <div className="badge accuracy">
              <span className="label">Accuracy</span>
              <span className="value">99.5%</span>
            </div>
            <div className="badge model">
              <span className="label">Model</span>
              <span className="value">XGBoost+Optuna</span>
            </div>
          </div>
        </div>
      </div>
    </header>
  )
}
