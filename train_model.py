import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier

np.random.seed(42)

X = np.column_stack([
    np.random.randint(0, 13, 1000),
    np.random.randint(0, 151, 1000),
    np.random.randint(0, 81, 1000),
    np.random.randint(0, 3, 1000),
    np.random.randint(0, 11, 1000)
])

score = (
    X[:, 0] * 3 +
    X[:, 1] * 0.25 +
    X[:, 2] * 0.15 +
    X[:, 3] * 15 +
    X[:, 4] * 2
)

y = (score > 40).astype(int)

model = RandomForestClassifier(
    n_estimators=150,
    random_state=42
)

model.fit(X, y)

joblib.dump(model, "model.joblib")

print("Balanced demo model trained successfully!")
