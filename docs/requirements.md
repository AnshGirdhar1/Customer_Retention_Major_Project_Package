# Software Requirements Specification
## AI-Powered Customer Intelligence and Retention Platform

**Project ID:** BCA-S6-MAJOR-AI-001  
**Programme:** UG – BCA, Semester 6  
**Client:** CustomerTech India (anonymised for academic purposes)

> **Dataset note:** The current prototype uses a simulated synthetic dataset because no separate university dataset was included with the supplied workbook. Its results must not be represented as real CustomerTech India findings.

## 1. Purpose
The platform is an academic prototype that helps a retention analyst explore churn patterns, estimate an individual customer's churn risk and review an illustrative retention action.

## 2. Scope
**In scope:** load customer data; display churn KPIs; compare churn across segments; filter and inspect customers; estimate churn probability; assign Low/Medium/High risk; display retention suggestions and model metrics; package for local and Docker execution.

**Out of scope:** live CRM/billing integration; automatic customer contact or offers; production authentication and enterprise audit controls; real-time streaming; automated retraining; causal claims; production-grade guarantees.

## 3. Users
- Retention analyst/business user: reviews churn patterns and customer risk.
- Project evaluator: reviews requirements, prototype, model evidence and tests.
- Developer/administrator: runs and maintains the prototype.

## 4. Functional requirements

| ID | Requirement | Observable behaviour / acceptance criteria |
|---|---|---|
| FR-01 | Dataset loading | Application loads the customer CSV and makes records available. |
| FR-02 | Customer analytics | Dashboard displays total customers, churned customers and overall churn rate; values agree with dataset calculations. |
| FR-03 | Segment analytics | Dashboard displays churn rates by contract and internet-service category. |
| FR-04 | Customer exploration | User filters the customer table by contract type; displayed records match the selected filter. |
| FR-05 | Churn prediction | User submits customer attributes and receives a probability between 0 and 1. |
| FR-06 | Risk classification | Probability maps to Low (<0.35), Medium (>=0.35 and <0.65), or High (>=0.65). |
| FR-07 | Retention recommendation | Application displays an illustrative recommendation after prediction. |
| FR-08 | Model evaluation | Accuracy, precision, recall, F1, ROC-AUC and confusion-matrix counts are available. |

## 5. Non-functional requirements

| ID | Requirement | Rationale |
|---|---|---|
| NFR-01 | Usability | Labels, charts and risk categories are understandable to non-technical users. |
| NFR-02 | Reliability | Required files load and supported inputs are processed without unexpected failure. |
| NFR-03 | Maintainability | UI, dataset, model artefact and output evidence are organised separately. |
| NFR-04 | Performance | Dashboard interactions and predictions complete in reasonable time on a typical development computer. |
| NFR-05 | Security/privacy | Secrets and real customer information are not committed to a public repository. This prototype is not production-secured. |
| NFR-06 | Portability | Dependencies are listed in requirements.txt and Dockerfile describes container packaging. |

## 6. Data requirements
The prototype uses `data/customer_churn_synthetic.csv`. The target is `Churn` (Yes/No). `customerID` is an identifier and is excluded from model features. Candidate predictors include tenure, contract, monthly/total charges, service subscriptions, payment method and selected customer attributes. Replace this synthetic dataset if the university supplies a mandatory dataset, then rerun analysis and model evaluation.

## 7. Business rules
1. Churn is encoded as Yes=1 and No=0.
2. `customerID` is excluded from predictive features.
3. Risk bands are illustrative: Low <0.35; Medium >=0.35 and <0.65; High >=0.65.
4. Predictions support human review; they do not automatically trigger customer actions.
5. Segment differences and model associations are not proof of causation.

## 8. Constraints and assumptions
This is an academic prototype. The dataset is simulated. Metrics apply only to a held-out test partition of that simulated data. Cloud-native and security items are design proposals unless separately implemented and verified.

## 9. Requirement traceability

| Requirement | Prototype evidence |
|---|---|
| FR-01 | `data/customer_churn_synthetic.csv`, data loading in `app.py` |
| FR-02 | KPI cards in `app.py` |
| FR-03 | Segment charts in `app.py` and `outputs/` |
| FR-04 | Customer explorer and contract filter in `app.py` |
| FR-05 | Prediction form and `models/churn_model.joblib` |
| FR-06 | Risk-band logic in `app.py` |
| FR-07 | Recommendation logic in `app.py` |
| FR-08 | `outputs/metrics.json` and evaluation section in `app.py` |

