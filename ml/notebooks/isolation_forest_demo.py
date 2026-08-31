from sklearn.ensemble import IsolationForest
import numpy as np
import joblib

X = np.array([[2500], [2100], [1980], [2300], [95000]])  # last one is the anomaly
model = IsolationForest(contamination=0.2, random_state=42)
model.fit(X)

def to_anomaly_score(raw_score: float) -> float:
    # placeholder normalization to the required 0-100 contract
    return round(min(max((0.5 - raw_score) * 100, 0), 100), 1)

print(model.predict(X))
print([to_anomaly_score(s) for s in model.decision_function(X)])

joblib.dump(model, "ml/models/iforest_v1.pkl")
loaded_model = joblib.load("ml/models/iforest_v1.pkl")
print("Reloaded model prediction:", loaded_model.predict(X))

