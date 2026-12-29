
# PlantCare AI V3

### AI-Powered Plant Disease Detection and Intelligent Health Monitoring

PlantCare AI V3 is an intelligent agricultural application that uses deep learning, image validation, plant verification and Explainable AI to identify potential plant diseases from leaf images and provide plant care guidance.

The application combines plant disease classification, prediction reliability assessment, visual explanations, historical data analysis and automated diagnosis reporting into a unified platform.

## Key Features

- AI-powered plant disease detection
- 15 plant classification categories
- EfficientNetB0-based deep learning model
- Plant Verifier system
- Image validation and screening
- Unsupported plant and non-plant image screening
- Prediction confidence assessment
- Uncertain prediction handling
- Top 3 AI predictions
- Explainable AI using Grad-CAM
- Disease information and symptoms
- Treatment and prevention guidance
- SQLite prediction history
- Searchable diagnosis records
- Prediction record management
- Interactive analytics dashboard
- Daily and monthly scan trends
- Disease frequency analysis
- AI confidence analysis
- PDF diagnosis reports
- CSV data export
- Professional Streamlit interface

## Supported Plants

| Plant | Classification Categories |
|---|---:|
| Tomato | 10 |
| Potato | 3 |
| Bell Pepper | 2 |
| Total | 15 |

## Technology Stack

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
| Matplotlib | Visualization |
| Grad-CAM | Explainable AI |
| ReportLab | PDF generation |
| Pillow | Image processing |
| Git | Version control |
| GitHub | Source code management |

## System Architecture

```text
User Uploads Image
        |
        v
Image Validation
        |
        v
Plant Verifier
        |
        v
Supported Input Screening
        |
        v
Image Preprocessing
        |
        v
Disease Classification Model
        |
        v
Prediction Reliability Assessment
        |
        v
Diagnosis and Top 3 Predictions
        |
        v
Grad-CAM Visualization
        |
        v
Disease Information and Guidance
        |
        v
SQLite Database
        |
        v
Analytics and Report Generation
```

## Plant Verifier System

The Plant Verifier provides an additional screening layer before disease classification.

Its objectives include:

- Identifying potentially unsupported plant images
- Screening non-plant inputs
- Reducing inappropriate disease predictions
- Improving prediction reliability
- Providing feedback when an input cannot be confidently accepted

The verifier is not guaranteed to reject every unsupported image. Further real-world evaluation is required.

## Prediction Reliability System

The reliability system evaluates model confidence and prediction uncertainty.

The application provides:

- Predicted plant species
- Predicted disease category
- Plant health status
- AI confidence score
- Reliability level
- Top 3 predictions
- Uncertain prediction warnings

Confidence scores represent model outputs and should not be interpreted as verified diagnostic accuracy.

## Explainable AI

Grad-CAM generates visual heatmaps highlighting image regions that influence the model's predictions.

The application displays:

- Original plant image
- Grad-CAM heatmap
- Grad-CAM overlay

These visualizations support model interpretability but do not establish the exact infected area or disease severity.

## Analytics Dashboard

The interactive analytics dashboard provides:

- Total plant scans
- Healthy predictions
- Diseased predictions
- Uncertain predictions
- Average AI confidence
- Most frequently predicted disease
- Plant health distribution
- Plant species distribution
- Disease frequency analysis
- Daily and monthly scan trends
- AI confidence distribution

Analytics are generated from stored prediction records rather than independently verified diagnoses.

## Prediction History

SQLite is used to store prediction records locally.

Available features include:

- Historical prediction records
- Plant and disease search
- Confidence and reliability information
- Date and time tracking
- Individual record deletion
- History clearing
- CSV export

## PDF Report Generation

The application generates downloadable PDF diagnosis reports containing prediction results, confidence information, plant care guidance and available Grad-CAM visualizations.

## Project Structure

```text
PlantCare_AI_V3_App/
|-- assets/
|-- config/
|   |-- hybrid_class_mapping.json
|   |-- hybrid_index_to_class.json
|   |-- hybrid_model_config.json
|   |-- hybrid_preprocessing_config.json
|   |-- verifier_class_names.json
|-- core/
|   |-- __init__.py
|   |-- prediction_engine.py
|   |-- plant_verifier.py
|   |-- image_validator.py
|   |-- reliability.py
|   |-- gradcam.py
|   |-- database.py
|   |-- disease_database.py
|   |-- analytics.py
|   |-- analytics_dashboard.py
|   |-- report_generator.py
|   |-- ui_styles.py
|-- models/
|   |-- PlantCare_AI_V3_Hybrid_Best.keras
|   |-- plant_verifier_v3_candidate.keras
|   |-- plant_verifier_v3_metadata.json
|-- tests/
|-- utils/
|-- app.py
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Development Environment

| Component | Version |
|---|---|
| Python | 3.12.2 |
| TensorFlow | 2.21.0 |
| Keras | 3.13.2 |
| Streamlit | 1.69.0 |
| NumPy | 2.1.3 |
| Pandas | 3.1.2 |
| Pillow | 13.0.0 |
| Plotly | 7.3.0 |
| ReportLab | 5.2.0 |
| Matplotlib | 3.11.2 |

## Installation

Clone the repository:

```bash
git clone https://github.com/hp5283077/PlantCare-AI-V3.git
cd PlantCare-AI-V3
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate the environment on Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## How to Use

1. Open the Plant Diagnosis page.
2. Upload a supported plant leaf image.
3. Select Analyze Plant.
4. Review the validation and prediction results.
5. Examine the confidence and reliability information.
6. View the Grad-CAM visualization when available.
7. Review disease information and plant care guidance.
8. Download the PDF diagnosis report.
9. Explore prediction history and analytics.

## Dataset

The disease classification model was developed using the PlantVillage dataset, covering 15 healthy and diseased plant categories across tomato, potato and bell pepper.

PlantVillage dataset reference:

https://github.com/spMohanty/PlantVillage-Dataset

## Testing and Validation

The project includes development and evaluation scripts for:

- Model loading
- Image preprocessing
- Disease prediction
- Plant verification
- Image validation
- Grad-CAM generation
- Real-world image evaluation
- Dataset leakage investigation

Some evaluation scripts require local datasets or experimental models that are not included in the repository.

## Limitations

- Disease classification supports only trained plant categories.
- Predictions may be affected by lighting, background and image quality.
- Unsupported plants may produce incorrect predictions.
- Plant verification may incorrectly accept or reject images.
- Confidence scores do not guarantee correctness.
- Grad-CAM does not measure disease severity.
- Real-world performance requires further evaluation.
- Local SQLite storage is not designed for secure multi-user cloud persistence.

## Future Enhancements

- Additional plant species
- Larger real-world training datasets
- Improved Plant Verifier performance
- Improved unsupported image detection
- Multilingual support
- Mobile application
- Weather-based disease risk assessment
- Cloud database integration
- User authentication
- Advanced agricultural recommendations

## Deployment Status

Local application development and testing have been performed.

Online deployment is planned.

## Developer


## Developers

- **Harini Priya**
- **Rohini**

B.Tech CSE - Artificial Intelligence and Machine Learning

Vels University


## Project Vision

To combine artificial intelligence and agriculture to support accessible, intelligent and sustainable plant health monitoring.

## Disclaimer

PlantCare AI V3 is developed for educational and informational purposes. AI-generated predictions and treatment guidance should not replace professional agricultural advice.

---

**PlantCare AI V3 | Intelligent Agriculture | Explainable AI**
