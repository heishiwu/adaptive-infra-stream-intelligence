import numpy as np
import pandas as pd

def generate_stream(n=2000, drift_point=1000, seed=42):
    np.random.seed(seed)
    t = np.arange(n)
    base = np.sin(t/40) * 8
    noise = np.random.normal(0, 1, n)

    drift = np.zeros(n)
    drift[drift_point:] = np.linspace(0, 6, n-drift_point)

    signal = base + noise + drift

    anomalies = np.random.choice(n, 40, replace=False)
    signal[anomalies] += np.random.normal(12, 4, len(anomalies))

    label = np.zeros(n)
    label[anomalies] = 1

    return pd.DataFrame({"t": t, "value": signal, "label": label})