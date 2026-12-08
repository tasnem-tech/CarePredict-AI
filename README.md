
<div align="center">

# 🏥 CarePredict AI

### Intelligent Healthcare Analytics & Machine Learning

*An end-to-end machine learning platform for simulated hospital readmission risk prediction.*

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-AI-8A2BE2?style=for-the-badge)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Testing-009688?style=for-the-badge&logo=pytest)
![GitHub Actions](https://img.shields.io/badge/GitHub-Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)

---

<img src="assets/workflow.gif" width="850" alt="CarePredict AI Workflow">

</div>

## 📌 Project Overview

CarePredict AI is a Python-based healthcare machine learning application designed to demonstrate how predictive analytics can support healthcare research and risk assessment.

The project combines synthetic healthcare data, machine learning, statistical evaluation and interactive visualisation within a reproducible development workflow.

It demonstrates the practical application of artificial intelligence and data science to healthcare-related challenges.

## ✨ Key Features

- 🧠 Random Forest classification
- 📊 Interactive Streamlit dashboard
- 🏥 Simulated hospital readmission risk prediction
- 📁 Synthetic healthcare dataset with 3,000 records
- 📈 Machine learning performance evaluation
- 🔍 Feature importance analysis
- ⚙️ Reproducible model training
- 🧪 Automated unit testing
- 🔄 GitHub Actions continuous integration
- 🔐 Privacy-conscious synthetic data generation

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Synthetic Healthcare Data] --> B[Data Preparation]
    B --> C[Stratified Train-Test Split]
    C --> D[Random Forest Classifier]
    D --> E[Model Evaluation]
    E --> F[Saved ML Model]
    F --> G[Streamlit Dashboard]
    G --> H[Risk Prediction and Visualisation]
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation |
| NumPy | Numerical computation |
| Scikit-learn | Machine learning |
| Random Forest | Classification algorithm |
| Streamlit | Interactive web application |
| Joblib | Model persistence |
| Pytest | Automated testing |
| GitHub Actions | Continuous integration |

## 🤖 Machine Learning Methodology

The application uses a Random Forest classifier trained on synthetic healthcare records.

The machine learning pipeline includes:

1. Synthetic data generation
2. Feature preparation
3. Stratified training and testing split
4. Model training
5. Held-out performance evaluation
6. Model persistence
7. Interactive prediction

A 75:25 training and testing split is used to evaluate performance on unseen synthetic records.

## 📊 Model Evaluation

The project evaluates model performance using:

- ROC-AUC
- Average Precision
- Accuracy
- Precision
- Recall
- F1-Score
- Class prevalence
- Feature importance

Evaluation results can be reproduced by running the training script.

The default classification threshold of 0.5 is illustrative and has not been clinically validated.

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or 3.12
- pip
- Git

### 1. Create a virtual environment

```bash
python3 -m venv .venv
```

### 2. Activate the environment

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Train the machine learning model

```bash
python model.py
```

### 5. Launch the application

```bash
python -m streamlit run app.py
```

Open the local application in your browser:

http://localhost:8501

## 🧪 Testing and Quality Assurance

Run the automated test suite:

```bash
python -m pytest -q
```

The testing workflow covers:

- Data reproducibility
- Feature schema validation
- Model training
- Prediction probability validation

GitHub Actions automatically runs the configured tests on pushes and pull requests.

## 🔐 Responsible AI and Data Privacy

CarePredict AI uses entirely synthetic healthcare data.

No real patient records or confidential healthcare information are collected, stored or processed.

The project follows a responsible AI approach by documenting model assumptions, evaluation limitations and intended usage.

## ⚠️ Limitations

- Synthetic data does not represent real clinical populations.
- Model performance does not establish clinical effectiveness.
- No external clinical validation has been performed.
- No formal fairness audit or clinical calibration has been completed.
- Feature importance does not establish causation.
- Only trusted model artifacts should be loaded.

This application is intended for educational, research demonstration and portfolio purposes only. It must not be used for medical diagnosis or patient care decisions.

## 🗺️ Future Development Roadmap

- [x] Synthetic healthcare data generation
- [x] Random Forest classification
- [x] Interactive Streamlit dashboard
- [x] Model performance evaluation
- [x] Automated testing
- [x] GitHub Actions integration
- [ ] Logistic Regression and XGBoost comparison
- [ ] SHAP explainability
- [ ] Model calibration
- [ ] FastAPI integration
- [ ] Docker containerisation
- [ ] MLflow experiment tracking
- [ ] Model monitoring
- [ ] Cloud deployment

## 💡 Skills Demonstrated

- Python Software Development
- Artificial Intelligence
- Machine Learning Engineering
- Predictive Analytics
- Data Science
- Healthcare Analytics
- Statistical Model Evaluation
- Data Visualisation
- Software Testing
- Continuous Integration
- Responsible AI

## 👩‍💻 Author

**Tasnem Islam Prome**

Applied Computing | Python | Artificial Intelligence | Machine Learning | Data Analytics

Passionate about developing intelligent, data-driven solutions that address real-world challenges through technology, research and responsible innovation.

---

<div align="center">

### ⭐ If you find this project useful, consider starring the repository!

**Built with Python, Machine Learning and a passion for innovation.**

![Made with Python](https://img.shields.io/badge/Made%20with-Python-blue?style=flat-square&logo=python)
![Portfolio Project](https://img.shields.io/badge/Project-AI%20Portfolio-purple?style=flat-square)
![Responsible AI](https://img.shields.io/badge/Responsible-AI-green?style=flat-square)

</div>
