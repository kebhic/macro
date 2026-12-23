# L'oscillateur : multiplicateur et accélérateur
import numpy as np

def oscille(alpha, beta, G=1, n=9):
    Y = [0.0, 0.0]
    for _ in range(n):
        Y.append(G + alpha * (1 + beta) * Y[-1] - alpha * beta * Y[-2])
    return np.array(Y[2:])

print(oscille(0.5, 1))
racines = np.roots([1, -1, 0.5])    # z^2 - z + 0.5 = 0
print(np.abs(racines).round(4))     # module inférieur à 1 : amorti
