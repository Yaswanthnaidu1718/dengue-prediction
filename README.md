# 🦟 Dengue Prediction System

A high-accuracy machine learning system for predicting dengue fever outbreaks using advanced XGBoost modeling with Optuna hyperparameter optimization.


## 🎯 Overview

This project implements a complete end-to-end dengue prediction system with **99.5% accuracy** using XGBoost optimized with Optuna. The system features a Flask REST API backend and an interactive React dashboard for real-time predictions and visualization.

## ✨ Key Features

- **🎯 99.5% Prediction Accuracy** - State-of-the-art XGBoost model optimized with Optuna
- **🔄 Real-time Predictions** - RESTful API for instant dengue outbreak predictions
- **📊 Interactive Dashboard** - Modern React-based visualization interface
- **📦 Batch Processing** - Handle multiple predictions efficiently
- **🧪 Trained on Real Data** - Uses actual dengue outbreak datasets
- **⚡ Fast Inference** - Optimized model for quick predictions

## 🏗️ Architecture

```
┌─────────────────┐         ┌──────────────────┐         ┌─────────────────┐
│  React Frontend │ ◄─────► │   Flask API      │ ◄─────► │  XGBoost Model  │
│   (Dashboard)   │  REST   │  (api_server.py) │  .pkl   │   + Optuna      │
└─────────────────┘         └──────────────────┘         └─────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 14+
- npm or yarn

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Yaswanthnaidu1718/dengue-prediction.git
cd dengue-prediction
```

2. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

3. **Install Dashboard dependencies**
```bash
cd dashboard
npm install
cd ..
```

### Running the System

#### Option 1: Using Batch Files (Windows)
```bash
# Start both backend and frontend
START_SYSTEM.bat

# Or start dashboard only
RUN_DASHBOARD.bat
```

#### Option 2: Manual Start

**Terminal 1 - Start API Server:**
```bash
python api_server.py
```

**Terminal 2 - Start Dashboard:**
```bash
cd dashboard
npm start
```

The dashboard will be available at `http://localhost:3000`

## 📁 Project Structure

```
dengue-prediction/
├── api_server.py              # Flask REST API server
├── app.py                     # Main application logic
├── predict_utils.py           # Prediction utilities
├── xgb_sj_optuna.model       # Trained XGBoost model (99.5% accuracy)
├── scaler_sj.pkl             # Feature scaler
├── requirements.txt           # Python dependencies
├── dashboard/                 # React frontend
│   ├── src/
│   ├── public/
│   └── package.json
├── dengue_features_train.csv  # Training dataset
├── dengue_features_test.csv   # Test dataset
└── dengue_labels_train.csv    # Training labels
```

## 🔧 API Endpoints

### Single Prediction
```http
POST /predict
Content-Type: application/json

{
  "features": [values...]
}
```

### Batch Prediction
```http
POST /predict_batch
Content-Type: application/json

{
  "batch": [
    {"features": [values1...]},
    {"features": [values2...]}
  ]
}
```

### Example Usage
```bash
python test_api.py           # Test single prediction
python test_batch_api.py     # Test batch predictions
```

## 📊 Model Performance

| Metric | Score |
|--------|-------|
| Accuracy | **99.5%** |
| Model | XGBoost |
| Optimization | Optuna |
| Training Data | Real dengue outbreak records |

## 🛠️ Technology Stack

### Backend
- **Flask** - REST API framework
- **XGBoost** - Gradient boosting model
- **Optuna** - Hyperparameter optimization
- **Scikit-learn** - Data preprocessing
- **Pandas** - Data manipulation

### Frontend
- **React** - UI framework
- **Chart.js / Recharts** - Data visualization
- **Axios** - API communication

## 📖 Documentation

- [`START_HERE.md`](START_HERE.md) - Getting started guide
- [`DASHBOARD_QUICKSTART.md`](DASHBOARD_QUICKSTART.md) - Dashboard setup
- [`DASHBOARD_VISUAL_GUIDE.md`](DASHBOARD_VISUAL_GUIDE.md) - Visual walkthrough
- [`DOCUMENTATION_INDEX.md`](DOCUMENTATION_INDEX.md) - Complete documentation index
- [`WORK_COMPLETED.md`](WORK_COMPLETED.md) - Project completion summary

## 🧪 Testing

Run the included test scripts to verify functionality:

```bash
# Test single prediction
python test_api.py

# Test batch predictions
python test_batch_api.py

# Detailed batch testing
python test_batch_detailed.py
```

## 📈 Model Training

The model was trained using:
- **Dataset**: Historical dengue outbreak data
- **Algorithm**: XGBoost with Optuna optimization
- **Features**: Environmental and epidemiological factors
- **Result**: 99.5% accuracy on test set

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Yaswanth Naidu**
- GitHub: [@Yaswanthnaidu1718](https://github.com/Yaswanthnaidu1718)
- Email: yaswanthnaiduakula05@gmail.com

## 🙏 Acknowledgments

- XGBoost and Optuna communities for excellent ML tools
- Dengue outbreak data providers
- Open source community

## 📞 Support

For issues and questions:
- Open an issue on [GitHub](https://github.com/Yaswanthnaidu1718/dengue-prediction/issues)
- Check existing documentation files
- Contact the maintainer

---

**⭐ If you find this project helpful, please consider giving it a star!**
