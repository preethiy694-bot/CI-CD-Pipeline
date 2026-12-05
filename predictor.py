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

    probability = model.predict_proba(values)[0][1] * 100

    if probability < 35:
        risk = "LOW"
    elif probability < 65:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    reasons = []

    if features["changed_files"] > 5:
        reasons.append("Many files were modified")

    if features["lines_added"] > 50:
        reasons.append("Large number of lines added")

    if features["lines_deleted"] > 30:
        reasons.append("Large number of lines deleted")

    if features["dependency_changes"] > 0:
        reasons.append("Dependency files were modified")

    if features["python_changes"] > 3:
        reasons.append("Multiple Python files were changed")

    if not reasons:
        reasons.append(
            "No individual high-risk change indicators detected"
        )

    if risk == "HIGH":
        reasons.append("The demo ML model assigned a high risk score")
    elif risk == "MEDIUM":
        reasons.append("The demo ML model assigned a moderate risk score")
    else:
        reasons.append("The demo ML model assigned a low risk score")

    return risk, round(probability, 2), reasons
