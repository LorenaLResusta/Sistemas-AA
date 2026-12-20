import numpy as np
rng = np.random.default_rng(1)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float)
y = np.array([[0], [1], [1], [0]], float)                       # XOR
W1, b1 = rng.normal(0, 1, (2, 4)), np.zeros(4)                   # capa oculta de 4 neuronas
W2, b2 = rng.normal(0, 1, (4, 1)), np.zeros(1)                   # neurona de salida
sigmoide = lambda z: 1 / (1 + np.exp(-z))
for epoca in range(5000):
    h = np.tanh(X @ W1 + b1)                                     # 1. hacia delante
    p = sigmoide(h @ W2 + b2)
    perdida = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))  # 2. pérdida (entropía cruzada)
    dz2 = (p - y) / len(X)                                       # 3. retropropagación
    dW2, db2 = h.T @ dz2, dz2.sum(0)
    dh = dz2 @ W2.T * (1 - h ** 2)
    dW1, db1 = X.T @ dh, dh.sum(0)
    for P, G in ((W1, dW1), (b1, db1), (W2, dW2), (b2, db2)):    # 4. descenso de gradiente
        P -= 0.5 * G
    if epoca in (0, 100, 1000, 4999):
        print(epoca, round(perdida, 4))
print(p.round(3).ravel())
