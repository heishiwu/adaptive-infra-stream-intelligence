import os
import pandas as pd
from src.data_generator import generate_stream
from src.baseline import RollingZScore
from src.model import AdaptiveModel
from src.evaluation import metrics
from src.visualization import plot

os.makedirs("outputs", exist_ok=True)

df = generate_stream()
x = df["value"].values
y = df["label"].values

baseline = RollingZScore()
b_pred = baseline.predict(x)

model = AdaptiveModel()
model.fit(x[:1500])
m_pred = model.predict(x)

bp = metrics(y, b_pred)
mp = metrics(y, m_pred)

pd.DataFrame([
    ["baseline", *bp],
    ["adaptive", *mp]
], columns=["model","precision","recall","f1"]).to_csv("outputs/metrics.csv", index=False)

plot(df["t"], y, b_pred, m_pred)
print("done")