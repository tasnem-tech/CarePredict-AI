# CarePredict AI

An end-to-end Python machine learning portfolio demonstration of simulated hospital readmission risk. No real patient records are used.

## Run locally

Use Python 3.11 or 3.12.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python model.py
python -m streamlit run app.py
```

On Windows activate with `.venv\Scripts\activate` instead.

## Architecture

Synthetic data generator → stratified train/test split → random forest → held-out evaluation → saved model → Streamlit interface.

## Methodology

Five synthetic predictors feed a probabilistic label generator. The random forest learns this simulated relationship. Evaluation reports ROC-AUC, average precision, prevalence and threshold-based classification metrics on a held-out 25% split. Run training to reproduce the metrics. The 0.5 classification threshold is illustrative, not clinically selected.

## Testing

`python -m pytest -q` checks reproducibility, feature schema, training and prediction probabilities. GitHub Actions runs the tests on pushes and pull requests.

## Limitations

Synthetic labels are generated from an assumed formula; results do not establish real-world predictive validity. There is no external validation, clinical calibration, fairness audit or clinical approval. Feature importance is global and not causal. Do not enter patient information or use this application for care decisions. Only load trusted joblib artifacts.

## Portfolio extensions

Compare against logistic regression, add calibration curves, evaluate subgroup performance on appropriate data, and implement SHAP explanations. These extensions are not implemented in this version.
