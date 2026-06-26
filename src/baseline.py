import numpy as np

class RollingZScore:
    def __init__(self, window=25, threshold=3):
        self.window = window
        self.threshold = threshold

    def predict(self, x):
        y = []
        for i in range(len(x)):
            if i < self.window:
                y.append(0)
                continue
            w = x[i-self.window:i]
            z = abs((x[i]-np.mean(w)) / (np.std(w)+1e-6))
            y.append(1 if z > self.threshold else 0)
        return np.array(y)