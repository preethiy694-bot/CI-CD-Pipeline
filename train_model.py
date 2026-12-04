
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier

# Demonstration training data (synthetic)
np.random.seed(42)

X = np.random.randint(0, 100, (500, 5))

# Demo labels based on change-risk rules
y = (
    (X[:, 0] > 15) |
    (X[:, 1] > 50) |
    (X[:, 3] > 0)
).astype(int)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

joblib.dump(model, "model.joblib")

print("Demo ML model trained and saved!")
