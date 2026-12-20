"""Q-learning para decidir cuándo reequilibrar una estación de BiciTuria.

Estado: bicis en la estación (0 a 10). Acciones: no hacer nada, traer 3 bicis
o llevarse 3. Cada hora salen y llegan bicis al azar (salen algo más).
Recompensa: −10 si la estación queda vacía o llena, −2 por mover la furgoneta.
Uso: python3 refuerzo.py
"""
import numpy as np

CAP, ACCIONES, NOMBRES = 10, [0, +3, -3], ["nada", "traer", "llevar"]
rng = np.random.default_rng(0)


def paso(s, a):
    s = int(np.clip(s + ACCIONES[a], 0, CAP))
    s = int(np.clip(s + rng.choice([-2, -1, 0, 1, 2], p=[.25, .2, .2, .2, .15]), 0, CAP))
    r = -10 if s in (0, CAP) else 0
    return s, r - (2 if a else 0)


def entrenar(episodios=3000, alfa=0.1, gamma=0.9, eps=0.1):
    Q = np.zeros((CAP + 1, len(ACCIONES)))
    for _ in range(episodios):              # cada episodio es un día de 24 horas
        s = 5
        for _ in range(24):
            a = rng.integers(len(ACCIONES)) if rng.random() < eps else int(Q[s].argmax())
            s2, r = paso(s, a)
            Q[s, a] += alfa * (r + gamma * Q[s2].max() - Q[s, a])
            s = s2
    return Q


def evaluar(politica, dias=2000):
    total = 0
    for _ in range(dias):
        s = 5
        for _ in range(24):
            s, r = paso(s, politica(s))
            total += r
    return total / dias


if __name__ == "__main__":
    Q = entrenar()
    print("Política aprendida:", {s: NOMBRES[int(Q[s].argmax())] for s in range(CAP + 1)})
    print(f"No mover nunca:  {evaluar(lambda s: 0):6.1f}")
    print(f"Aprendida:       {evaluar(lambda s: int(Q[s].argmax())):6.1f}")
    print(f"Regla a mano:    {evaluar(lambda s: 1 if s <= 2 else (2 if s >= 8 else 0)):6.1f}")
