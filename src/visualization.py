import matplotlib.pyplot as plt

def plot(t, y, a, b):
    plt.figure()
    plt.plot(t, y, label="true")
    plt.plot(t, a, label="baseline")
    plt.plot(t, b, label="adaptive")
    plt.legend()
    plt.tight_layout()
    plt.savefig("outputs/result.png")