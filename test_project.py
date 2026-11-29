import json
from pathlib import Path
import pandas as pd
import joblib

ROOT = Path(__file__).parent

def test_dataset_loads_and_has_expected_schema():
    df = pd.read_csv(ROOT / "data/customer_churn_synthetic.csv")
    assert len(df) == 3000
    assert "Churn" in df.columns
    assert set(df["Churn"].unique()) <= {"Yes", "No"}

def test_customer_ids_are_unique():
    df = pd.read_csv(ROOT / "data/customer_churn_synthetic.csv")
    assert df["customerID"].is_unique

def test_model_artifact_loads():
    model = joblib.load(ROOT / "models/churn_model.joblib")
    assert hasattr(model, "predict_proba")

def test_model_returns_probability_between_zero_and_one():
    df = pd.read_csv(ROOT / "data/customer_churn_synthetic.csv")
    X = df.drop(columns=["Churn", "customerID"]).head(5)
    model = joblib.load(ROOT / "models/churn_model.joblib")
    classifier = model.named_steps["clf"]
    if not hasattr(classifier, "multi_class"):
        classifier.multi_class = "auto"
    probabilities = model.predict_proba(X)[:, 1]
    assert len(probabilities) == 5
    assert ((probabilities >= 0) & (probabilities <= 1)).all()

def test_metrics_file_contains_required_measures():
    metrics = json.loads((ROOT / "outputs/metrics.json").read_text())
    for key in ["accuracy", "precision", "recall", "f1", "roc_auc", "confusion_matrix"]:
        assert key in metrics
