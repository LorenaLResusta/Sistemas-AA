"""Red convolucional que lee los dígitos del código de las bicis de BiciTuria.

Usa los dígitos manuscritos de 8×8 píxeles que trae scikit-learn (load_digits),
así que no hay que descargar nada. Entrena en CPU en unos segundos.
Uso: python3 cnn_digitos.py          (entrena y guarda lector.pt)
"""
import numpy as np
import torch
import torch.nn as nn
from sklearn.datasets import load_digits
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split


class LectorCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.extractor = nn.Sequential(
            nn.Conv2d(1, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),    # 8×8 → 16 mapas de 4×4
            nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2))   # → 32 mapas de 2×2
        self.clasificador = nn.Sequential(
            nn.Flatten(), nn.Linear(32 * 2 * 2, 64), nn.ReLU(), nn.Linear(64, 10))

    def forward(self, x):
        return self.clasificador(self.extractor(x))


def datos():
    d = load_digits()
    X = d.images / 16.0                                  # píxeles de 0 a 1
    return train_test_split(X, d.target, test_size=0.25, random_state=0, stratify=d.target)


def tensor(X):
    return torch.tensor(X, dtype=torch.float32).unsqueeze(1)   # (n, 1 canal, 8, 8)


def entrenar(epocas=30, lr=1e-3, lote=64):
    torch.manual_seed(0)
    Xtr, Xte, ytr, yte = datos()
    A, B, At, Bt = tensor(Xtr), torch.tensor(ytr), tensor(Xte), torch.tensor(yte)
    red = LectorCNN()
    opt = torch.optim.Adam(red.parameters(), lr)
    perdida = nn.CrossEntropyLoss()
    for epoca in range(1, epocas + 1):
        red.train()
        orden = torch.randperm(len(A))
        for i in range(0, len(A), lote):
            idx = orden[i:i + lote]
            opt.zero_grad()
            l = perdida(red(A[idx]), B[idx])
            l.backward()
            opt.step()
        if epoca % 10 == 0:
            red.eval()
            with torch.no_grad():
                acierto = (red(At).argmax(1) == Bt).float().mean().item()
            print(f"época {epoca:2d} · pérdida {l.item():.3f} · acierto en test {acierto:.3f}")
    return red, At, yte


if __name__ == "__main__":
    red, At, yte = entrenar()
    print("parámetros:", sum(p.numel() for p in red.parameters()))
    with torch.no_grad():
        pred = red(At).argmax(1).numpy()
    cm = confusion_matrix(yte, pred)
    print("aciertos:", cm.trace(), "de", len(yte))
    torch.save(red.state_dict(), "lector.pt")            # solo los pesos, no código
    print("guardado en lector.pt")
