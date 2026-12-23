# IS-LM : deux équations linéaires, deux inconnues
import numpy as np

def islm(G, m=60):
    A = np.array([[0.40, 10],     # IS :  0.40 Y + 10 i = 100 + G
                  [0.25, -10]])   # LM :  0.25 Y - 10 i = m
    return np.linalg.solve(A, [100 + G, m])

print("depart ", islm(100).round(3))
print("relance", islm(120).round(3))
