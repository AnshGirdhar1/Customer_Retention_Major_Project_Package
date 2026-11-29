# Software Test Plan and Test Evidence
## AI-Powered Customer Intelligence and Retention Platform

**Project ID:** BCA-S6-MAJOR-AI-001

> The test cases below define checks to perform. Fill in actual results only after running them in your environment. Do not mark unexecuted tests as passed.

## 1. Objective
Validate dataset loading, model loading, prediction output, evaluation metrics and key user-facing application workflows.

## 2. Test environment
- Operating system: Windows 10/11 or another supported Python environment
- Python: 3.10 or newer
- Dependencies: `requirements.txt`
- Application: Streamlit
- Test runner: pytest
- Dataset: `data/customer_churn_synthetic.csv`

## 3. Preconditions and commands
1. Extract or clone the project.
2. Install dependencies.
3. Ensure the dataset and model artefact are present.
4. Run commands from the project root.

```bash
python -m pip install -r requirements.txt
python -m pip install pytest
python -m pytest -v
```

On Windows, `RUN_DEMO_WINDOWS.bat` can create the virtual environment, install dependencies and start the app.

## 4. Automated functional test cases

| Test ID | Test scenario | Expected result |
|---|---|---|
| TC-01 | Dataset schema and loading | CSV loads, has 3,000 rows, includes `Churn`, and target values are Yes/No. |
| TC-02 | Customer ID uniqueness | All `customerID` values are unique. |
| TC-03 | Model artefact loading | Saved model loads and exposes `predict_proba`. |
| TC-04 | Prediction probability | Five sample records return five probabilities between 0 and 1 inclusive. |
| TC-05 | Evaluation metrics file | JSON contains accuracy, precision, recall, F1, ROC-AUC and confusion matrix. |

## 5. Test execution record
<img width="693" height="102" alt="image" src="https://github.com/user-attachments/assets/5dff5e44-e819-47f2-80a6-054a1b42d48d" />
