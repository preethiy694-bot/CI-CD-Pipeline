
import joblib
import numpy as np

model = joblib.load("model.joblib")

def predict_risk(features):
    values = np.array([[
        features["changed_files"],
        features["lines_added"],
        features["lines_deleted"],
        features["dependency_changes"],
        features["python_changes"]
    ]])

    probability = model.predict_proba(values)[0][1]

    if probability < 0.35:
        risk = "LOW"
    elif probability < 0.65:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    reasons = []

    if features["dependency_changes"] > 0:
        reasons.append("Dependency files modified")

    if features["changed_files"] > 5:
        reasons.append("Multiple files modified")

    if features["lines_added"] > 50:
        reasons.append("Large code additions")

    if not reasons:
        reasons.append("No major change indicators detected")

    return risk, round(probability * 100, 2), reasons
