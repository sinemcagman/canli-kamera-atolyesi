# ADIM 5 — kendi efektin. Tek kural: kare alır, AYNI BOYUTTA kare döndürür (uint8).
# t = program başlayalı geçen saniye; zamanla değişen efektler için.
from __future__ import annotations

import numpy as np


def popart(kare: np.ndarray, t: float) -> np.ndarray:
    """Örnek: kareyi küçült, dört köşeye farklı renk sırasıyla koy."""
    k = kare[::2, ::2]
    ust = np.hstack([k, 255 - k])
    alt = np.hstack([k[:, :, [1, 2, 0]], k[:, :, [2, 0, 1]]])
    return np.vstack([ust, alt])


def termal(kare: np.ndarray, t: float) -> np.ndarray:
    """Termal kamera: koyu yerler mavi, orta tonlar kırmızı, açık yerler sarı."""
    g = kare.mean(axis=2)
    r = np.interp(g, [0, 128, 255], [20, 220, 255])
    y = np.interp(g, [0, 128, 255], [20, 50, 240])
    m = np.interp(g, [0, 128, 255], [120, 60, 60])
    return np.stack([r, y, m], axis=2).astype(np.uint8)


def dalga(kare: np.ndarray, t: float) -> np.ndarray:
    """Su altı: her satırı sinüs kadar yana kaydır. t sayesinde dalga akar."""
    sonuc = np.empty_like(kare)
    for y in range(kare.shape[0]):
        kayma = int(12 * np.sin(y / 25 + 4 * t))
        sonuc[y] = np.roll(kare[y], kayma, axis=0)
    return sonuc


# Yeni efektini yazınca buraya ekle: "isim": fonksiyon
EFEKTLER = {"Pop-art": popart, "Termal": termal, "Dalga": dalga}
