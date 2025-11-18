# Dengue Forecasting Dashboard – React + Vite

A modern, responsive web dashboard for the Dengue outbreak forecasting system using **React 18**, **TypeScript**, **Vite**, and **CSS3**. Provides interactive visualization of predictions, model analytics, and multiple prediction modes.

## Features

### 🎨 UI/UX
- **Dark-aware color scheme**: Sky blue gradient theme with smooth transitions
- **Fully responsive**: Mobile-first design (768px breakpoints)
- **Glassmorphism & Neumorphic elements**: Modern gradient cards, frosted glass nav
- **Animated interactions**: Floating logo, smooth page transitions, animated loaders
- **Accessibility**: WCAG-compliant colors, semantic HTML

### 📊 Dashboard Pages
1. **Dashboard Tab** - Real-time metrics, risk thresholds, system overview
2. **Analytics Tab** - Feature importance charts, model performance stats, insights
3. **Predict Tab** - Three prediction modes with responsive forms

### 🔮 Prediction Modes
- **Manual Input**: Form-based prediction with weather parameters (year, week, temp, humidity, etc.)
- **Real-Time Weather**: Auto-fetch current San Juan weather via Open-Meteo API
- **Batch Upload**: CSV upload for multiple predictions (dengue_features_test.csv format)

### 📈 Analytics
- Feature importance visualization (top 8 features)
- Model accuracy & MAPE metrics with progress bars
- Contextual insights about temporal, weather, and seasonal patterns

## Project Structure

```
dashboard/
├── src/
│   ├── main.tsx                 # React entry point
│   ├── index.css               # Global styles + CSS variables
│   ├── App.tsx                 # Main layout & tab navigation
│   ├── App.css
│   └── components/
│       ├── Header.tsx          # Hero banner with model info badges
│       ├── Dashboard.tsx       # Overview with metric cards
│       ├── Analytics.tsx       # Feature importance & stats
│       ├── PredictionPanel.tsx # Three-mode prediction interface
│       ├── MetricCard.tsx      # Reusable KPI card component
│       ├── GradientCard.tsx    # Risk threshold visualization
│       ├── RiskBox.tsx         # Prediction result display
│       └── [component].css     # Scoped styles
├── index.html                  # HTML entry point
├── vite.config.ts             # Vite configuration
├── tsconfig.json              # TypeScript config
├── package.json               # Dependencies
└── .gitignore
```

## Setup & Running

### Prerequisites
- Node.js 16+ & npm/yarn
- Port 5173 available (default Vite dev server)

### Installation

```powershell
cd dashboard
npm install
```

### Development

```powershell
npm run dev
```

Starts Vite dev server → open http://localhost:5173

### Production Build

```powershell
npm run build
```

Output: `dashboard/dist/` (ready for static hosting)

## Component Architecture

### Header Component
- Floating logo animation
- Model metadata badges (Accuracy: 99.5%, XGBoost+Optuna)
- Responsive flex layout

### Dashboard Component
- **Metrics Grid**: 4 KPI cards (avg cases, peak week, risk level, accuracy)
- **Gradient Cards**: Risk thresholds with color-coded backgrounds
- **Info Section**: System explanation + features list

### Analytics Component
- **Feature Importance**: Animated horizontal bars (8 top features)
- **Performance Stats**: Accuracy, MAPE, training samples, feature count
- **Insights Grid**: 4 contextual cards explaining model behavior

### Prediction Panel Component
- **Mode Selector**: Toggle between manual, real-time, batch
- **Dynamic Input Forms**: Responsive grid layout adapts to screen size
- **File Upload**: Drag-drop enabled CSV input
- **Risk Box Result**: Color-coded output (🟢 LOW / 🟠 MEDIUM / 🔴 HIGH)

## Styling System

### CSS Variables (in `index.css`)
```css
--primary: #0066cc;           /* Main brand color */
--primary-light: #8ec5ff;    /* Lighter blue for gradients */
--primary-lighter: #d0eaff;  /* Lightest blue for backgrounds */
--secondary: #e74c3c;         /* Red for HIGH risk */
--warning: #f39c12;           /* Orange for MEDIUM risk */
--success: #27ae60;           /* Green for LOW risk */
--dark: #003b73;              /* Dark blue text */
--light: #eef7ff;             /* Light background */
```

### Responsive Breakpoints
- **Desktop**: Full multi-column layouts
- **Tablet (≤768px)**: Single-column, adjusted font sizes
- **Mobile (≤480px)**: Touch-friendly buttons, hidden elements

### Animation Classes
- `.fadeIn`: Component entry animation (0.4s)
- `.slideIn`: Vertical slide + fade (0.5s)
- `float`: Logo hover effect (3s infinite)
- `fillBar`: Progress bar animation (0.6s with stagger)
- `spin`: Loading spinner (1s infinite)

## Key Design Patterns

### Glassmorphism Navigation
```css
backdrop-filter: blur(10px);
background: rgba(255, 255, 255, 0.7);
```

### Gradient Cards
```css
background: linear-gradient(135deg, color1, color2);
border: 1px solid rgba(255, 255, 255, 0.2);
```

### Neumorphic Buttons
```css
box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1);
```

## Component Props

### `MetricCard`
```tsx
<MetricCard
  title="Average Cases/Week"
  value={156}
  unit="cases"
  icon="📉"
  trend="+12%"
  color="blue"
/>
```

### `GradientCard`
```tsx
<GradientCard
  title="🔴 High Risk Threshold"
  value="≥30 cases/week"
  description="Alert level is HIGH"
  bgGradient="linear-gradient(135deg, #e74c3c, #c0392b)"
/>
```

### `RiskBox`
```tsx
<RiskBox cases={45} risk="HIGH" />
```

## Future Enhancements

1. **API Integration**: Connect to FastAPI backend for real predictions
2. **Time-Series Chart**: Plotly.js line chart for historical trend
3. **Export Functionality**: Download prediction results as CSV/PDF
4. **Dark Mode Toggle**: System preference detection + manual switch
5. **Advanced Filters**: Week range, city selection, risk level filter
6. **Real-Time Updates**: WebSocket connection for live metrics
7. **PWA Support**: Installable dashboard with offline mode

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari, Chrome Mobile)

## Performance Optimizations

- **Code Splitting**: Lazy component loading via React.lazy()
- **CSS-in-JS**: Scoped styles prevent conflicts
- **Vite Fast Refresh**: ~50ms hot module replacement
- **Production Build**: ~80KB gzipped (core + React + styles)

## Troubleshooting

### Port 5173 Already in Use
```powershell
# Use different port
npm run dev -- --port 3000
```

### Module Not Found Errors
```powershell
# Reinstall dependencies
rm -r node_modules package-lock.json
npm install
```

### TypeScript Errors
```powershell
# Rebuild TypeScript
npm run build
```

## Deployment

### Vercel
```powershell
npm install -g vercel
vercel
```

### Netlify
```bash
npm run build
# Drag dist/ folder to Netlify
```

### Self-Hosted
```powershell
npm run build
# Serve dist/ with nginx/apache
```

## License

Same as parent Dengue Forecasting System project.
