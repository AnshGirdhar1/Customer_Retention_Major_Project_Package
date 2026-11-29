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

Start the application separately:

```bash
streamlit run app.py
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
Complete after running `python -m pytest -v`.

| Test ID | Actual result / observed output | Status (Pass/Fail) | Date | Evidence |
|---|---|---|---|---|
| TC-01 | __________________________ | ______ | ______ | ______ |
| TC-02 | __________________________ | ______ | ______ | ______ |
| TC-03 | __________________________ | ______ | ______ | ______ |
| TC-04 | __________________________ | ______ | ______ | ______ |
| TC-05 | __________________________ | ______ | ______ | ______ |

**Total executed:** ____  **Passed:** ____  **Failed:** ____  **Not run:** ____

## 6. Manual application checks

| Test ID | Manual check | Expected result | Actual result / status |
|---|---|---|---|
| MT-01 | Open dashboard in browser | Dashboard and KPI cards are visible. | __________________ |
| MT-02 | Select a contract filter | Customer table shows matching records only. | __________________ |
| MT-03 | Submit valid customer attributes | Probability and risk category are displayed. | __________________ |
| MT-04 | Review model evaluation section | Evaluation metrics are visible. | __________________ |
| MT-05 | Review recommendation | Illustrative action is displayed after prediction. | __________________ |

## 7. Defects, limitations and corrective actions

| Defect / limitation | Impact | Action taken / planned | Status |
|---|---|---|---|
| Separate university dataset was not supplied with the workbook. | Current findings cannot be claimed as real client or university-dataset results. | Use clearly labelled synthetic data; replace and rerun if the required dataset is supplied. | Documented |
| Scikit-learn artefacts may be version-sensitive. | A saved model may fail to load/predict under a different library version. | Keep compatible dependency versions and verify in target environment. | To verify |
| No live CRM or production database integration. | No live customer events or operational retention actions. | Document as out of scope; consider API/database integration as future work. | Documented |

Record any additional issues discovered:

| Defect ID | Description | Severity | Corrective action | Retest result |
|---|---|---|---|---|
| DEF-01 | __________________ | ______ | __________________ | ______ |
| DEF-02 | __________________ | ______ | __________________ | ______ |

## 8. Evidence to retain
Save genuine screenshots in an `evidence/` folder:
- `test_execution.png` — terminal showing actual pytest output.
- `dashboard.png` — running dashboard.
- `customer_explorer.png` — customer table and filter.
- `churn_prediction.png` — actual prediction result.
- `model_evaluation.png` — metrics shown in the application.

Do not submit screenshots that depict results not actually observed.

## 9. Exit criteria
- All planned automated tests have been executed.
- Actual observations and pass/fail outcomes are recorded.
- Failures have a documented defect and retest result.
- Manual application checks have been performed.
- Evidence screenshots correspond to the actual running application.
