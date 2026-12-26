# 💧 AquaPulse AI
### AI-Powered Water Shortage Prediction & Ward-Level Intelligence Platform

AquaPulse AI is a data science and machine learning project designed to analyze water demand, water availability, and shortage risk across different wards. It combines machine learning, deep learning, geospatial analysis, and interactive dashboards to support data-driven water resource planning.

---Live Link - https://aquapulse-ai07.streamlit.app/

## 🚀 Project Overview

Water resource planning requires understanding the relationship between water demand, available supply, population, weather conditions, and historical patterns.

AquaPulse AI explores these factors and provides:
- Water shortage risk prediction.
- Ward-level water intelligence.
- Historical shortage trend analysis.
- Geographic shortage visualization.
- Early warning reports.
- Data-driven recommendations.

**Study Area:** Bhubaneswar, Odisha, India  
**Coverage:** 40 simulated wards  
**Dataset:** 20,000 synthetic records covering 2024–2026.

---

## ✨ Key Features

### 1. Water Shortage Prediction
- Machine learning-based shortage classification.
- XGBoost prediction pipeline.
- Deep learning model comparison.
- Shortage risk probability analysis.

### 2. Ward Intelligence
- Ward-wise demand and availability analysis.
- Identification of higher-risk wards.
- Comparative water shortage analysis.

### 3. Shortage Trend Analysis
- Monthly shortage trends.
- Seasonal water demand analysis.
- Historical demand and availability patterns.

### 4. Geospatial Intelligence
- Interactive water shortage maps.
- Geographic risk visualization.
- Ward-level spatial analysis.

### 5. Early Warning System
- Shortage risk identification.
- Early warning reports.
- Ward-level recommendations.

### 6. Interactive Dashboard
Built with Streamlit and Plotly, the dashboard provides interactive visualizations and project insights.

---

## 🧠 Machine Learning Performance

The following results were obtained using the synthetic test dataset.

### XGBoost – Best Performing ML Model

| Metric | Result |
|---|---:|
| Accuracy | 81.57% |
| Precision | 83.97% |
| Recall | 78.34% |
| F1 Score | 81.06% |
| ROC-AUC | 0.8752 |

### Artificial Neural Network

| Metric | Result |
|---|---:|
| Accuracy | 80.93% |
| F1 Score | 80.45% |
| ROC-AUC | 0.8703 |

These metrics describe performance on this project's synthetic test data only.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn, XGBoost |
| Deep Learning | TensorFlow / Keras |
| Geospatial Analysis | Folium |
| Dashboard | Streamlit |
| Backend API | FastAPI, Uvicorn |
| Model Storage | Joblib |
| Development | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

---

## 🏗️ Project Architecture

```text
AquaPulseAI/
│
├── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│
├── models/
│   ├── best_model.joblib
│   ├── best_dl_model.joblib
│   └── other trained models
│
├── notebooks/
│   └── 1_data_exploration.ipynb
│
├── reports/
│   ├── eda_plots/
│   ├── figures/
│   └── maps/
│
├── src/
│   └── aqua_pulse/
│       ├── main.py
│       ├── prediction_api.py
│       ├── ward_api.py
│       ├── recommendation_engine.py
│       └── other project modules
│
├── requirements-deploy.txt
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites
- Python
- Git
- VS Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/shashankpandey9921/AquaPulseAI.git
```

### 2. Open the project directory

```bash
cd AquaPulseAI
```

### 3. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
```

### 4. Activate the environment

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```powershell
pip install -r requirements-deploy.txt
```

### 6. Run the Streamlit dashboard

```powershell
python -m streamlit run app.py
```

### 7. Run the FastAPI backend

Open another terminal:

```powershell
python -m uvicorn src.aqua_pulse.main:app --host 127.0.0.1 --port 8001 --reload
```

Access the API documentation at:

```text
http://127.0.0.1:8001/docs
```

---

## 📊 Project Modules

| Module | Purpose |
|---|---|
| Data Collection | Dataset preparation |
| Data Preprocessing | Cleaning and transformation |
| Exploratory Data Analysis | Statistical analysis and visualization |
| Feature Engineering | Historical and derived features |
| Machine Learning | Shortage risk classification |
| Deep Learning | Neural network model development |
| Geospatial Analysis | Ward-level mapping |
| Backend API | Prediction and ward endpoints |
| Dashboard | Interactive data visualization |
| Recommendation Engine | Ward-level recommendations |

---

## 🔮 Future Improvements

- Integration with verified municipal water datasets.
- Real-time water sensor integration.
- More extensive geographic validation.
- Model monitoring and retraining.
- Deployment of the complete dashboard and API.
- Improved prediction and recommendation capabilities.

---

## 🎯 Project Objective

The objective of AquaPulse AI is to demonstrate how data science, machine learning, deep learning, and geospatial analytics can be combined to explore water shortage patterns and support more informed water resource planning.

---

## 👨‍💻 Author

**Shashank Pandey**

B.Tech – Computer Science and Engineering

GitHub: [@shashankpandey9921](https://github.com/shashankpandey9921)

**Project Repository:** [AquaPulseAI](https://github.com/shashankpandey9921/AquaPulseAI)

---

⭐ If you find this project interesting, consider giving the repository a star!
