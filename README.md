# AI-Powered Customer Intelligence and Retention Platform

## Academic prototype
This package uses a **synthetic, simulated dataset created for this submission** because no university dataset was supplied. It is not an extract from CustomerTech India and must not be represented as real customer data.

## Deployed URL
https://customerretentionmajorprojectpackage-m9vzazpygmhffwqnwbqgzl.streamlit.app/


## Run locally
1. Install Python 3.10+.
2. Double click `RUN_DEMO_WINDOWS.bat`
3. Open http://localhost:8501 if the browser doesn't open automatically.

## Run with Docker
`docker build -t customer-retention .`
`docker run -p 8501:8501 customer-retention`

## Dataset
`data/customer_churn_synthetic.csv` contains 3,000 simulated customer records and 21 fields. The target is `Churn` (Yes/No). `customerID` is an identifier and excluded from model features.

## Model
Logistic Regression with class balancing, median imputation and standard scaling for numeric fields, most-frequent imputation and one-hot encoding for categorical fields. Stratified 80/20 train-test split, random_state=42.

## Holdout test metrics
- Accuracy: 0.753
- Precision: 0.683
- Recall: 0.770
- F1: 0.724
- ROC-AUC: 0.834
- Confusion matrix (TN, FP, FN, TP): 258, 90, 58, 194

## Important limitations
Synthetic data demonstrates the workflow only. Model metrics measure performance on a held-out subset of this simulated dataset and do not establish real-world performance. Risk bands and retention actions are illustrative and require validation with real business data and controlled experiments.

## Functional checks
Run `pytest -q` from the project directory. The included tests check the dataset schema, unique IDs, model loading, probability output and metrics file. Record the result from your own environment before submission.

Architecture diagram: `outputs/architecture_diagram.png`.
