
# 🌿 PlantCare AI V3

### AI-Powered Plant Disease Detection and Health Monitoring

PlantCare AI V3 is an intelligent agricultural application that uses deep learning and Explainable AI to identify potential plant diseases from leaf images and provide plant care guidance.

## 🚀 Key Features

- AI-powered plant disease detection
- 15 plant classification categories
- EfficientNetB0-based deep learning model
- Prediction confidence assessment
- Uncertain prediction handling
- Top 3 AI predictions
- Explainable AI using Grad-CAM
- Disease information and symptoms
- Treatment and prevention guidance
- SQLite prediction history
- Interactive analytics dashboard
- PDF diagnosis reports
- CSV data export
- Professional Streamlit interface

## 🌱 Supported Plants

| Plant | Classification Categories |
|---|---:|
| Tomato | 10 |
| Potato | 3 |
| Bell Pepper | 2 |
| Total | 15 |

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| TensorFlow | Deep learning |
| Keras | Model development |
| EfficientNetB0 | Image classification |
| Streamlit | Web application |
| SQLite | Database management |
| Pandas | Data analysis |
| NumPy | Numerical computation |
| Plotly | Interactive visualization |
| Grad-CAM | Explainable AI |
| ReportLab | PDF generation |
| Pillow | Image processing |

## 🧠 System Architecture

Leaf Image Upload
→ Image Preprocessing
→ Deep Learning Model
→ Prediction and Reliability Assessment
→ Grad-CAM Visualization
→ Disease Information
→ Database Storage
→ Analytics and Report Generation

## 📂 Project Structure

```text
PlantCare_AI_V3_App/
├── assets/
├── config/
├── core/
│   ├── prediction_engine.py
│   ├── reliability.py
│   ├── gradcam.py
│   ├── database.py
│   ├── disease_database.py
│   ├── analytics.py
│   ├── analytics_dashboard.py
│   ├── report_generator.py
│   └── ui_styles.py
├── models/
├── tests/
├── utils/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

## 📊 Dataset

The model was developed using the PlantVillage dataset, covering 15 healthy and diseased plant categories across tomato, potato and bell pepper.

## 🔍 Explainable AI

Grad-CAM generates visual heatmaps highlighting image regions that influence the model's predictions.

These visualizations help users understand AI decisions but do not establish the exact infected area or disease severity.

## ⚠️ Limitations

- Supports only trained plant categories.
- Predictions may be affected by lighting and image quality.
- Unsupported plants may produce incorrect predictions.
- Confidence scores do not guarantee correctness.
- Real-world performance requires further evaluation.

This application is intended for educational and informational purposes and does not replace professional agricultural advice.

## 🔮 Future Enhancements

- Additional plant species
- Larger real-world training datasets
- Multilingual support
- Mobile application
- Weather-based disease risk assessment
- Improved unsupported image detection

## 👩‍💻 Developer

**Harini Priya**

B.Tech CSE – Artificial Intelligence and Machine Learning

Vels University

## 🌍 Project Vision

To combine artificial intelligence and agriculture to support accessible, intelligent and sustainable plant health monitoring.
