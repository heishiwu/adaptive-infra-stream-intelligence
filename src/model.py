import numpy as np
from sklearn.ensemble import IsolationForest

class AdaptiveModel:
    def __init__(self):
        self.model = IsolationForest(n_estimators=120, contamination=0.03, random_state=42)

    def fit(self, X):
        self.model.fit(X.reshape(-1,1))

    def predict(self, X):
        score = self.model.decision_function(X.reshape(-1,1))
        thr = np.percentile(score, 5)
        return (score < thr).astype(int)