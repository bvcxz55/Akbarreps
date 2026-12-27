"""Semua rumus fisika (terpisah dari tampilan agar mudah diuji)."""
import numpy as np

def kondisi(m, F, mu_s, mu_k, v, g):
    """Kembalikan (gaya gesek, percepatan). Positif = ke kanan."""
    N = m * g
    if v != 0:                      # sudah bergerak: kinetis, melawan gerak
        gesek = -np.sign(v) * mu_k * N
    elif abs(F) <= mu_s * N:        # diam dan tetap diam: statis
        gesek = -F
    else:                           # mulai bergerak: kinetis, melawan F
        gesek = -np.sign(F) * mu_k * N
    return float(gesek), float((F + gesek) / m)

def hitung_gerak(m, F, mu_s, mu_k, v0, g, t):
    """Solusi eksak GLBB, maksimal dua fase (sebelum dan sesudah berhenti)."""
    gesek, a = kondisi(m, F, mu_s, mu_k, v0, g)
    fase = [dict(t=0.0, x=0.0, v=float(v0), a=a, gesek=gesek)]
    if v0 * a < 0 and -v0 / a < t[-1]:      # berhenti sebelum waktu habis
        ts = -v0 / a
        xs = v0 * ts + 0.5 * a * ts**2
        g2, a2 = kondisi(m, F, mu_s, mu_k, 0, g)
        fase.append(dict(t=ts, x=xs, v=0.0, a=a2, gesek=g2))
    x, v, ges = np.zeros_like(t), np.zeros_like(t), np.zeros_like(t)
    for p in fase:
        pilih = t >= p["t"]
        d = t[pilih] - p["t"]
        x[pilih] = p["x"] + p["v"] * d + 0.5 * p["a"] * d**2
        v[pilih] = p["v"] + p["a"] * d
        ges[pilih] = p["gesek"]
    titik = [p["x"] for p in fase] + [x[-1]]
    return dict(N=m * g, fase=fase, x=x, v=v, gesek=ges, jarak=float(np.abs(np.diff(titik)).sum()))

def hitung_aksi_reaksi(m1, m2, F, tk, t):
    """Dua benda saling dorong selama tk detik, lalu bergerak tetap."""
    hasil = []
    for x0, a in [(-1.0, -F / m1), (1.0, F / m2)]:
        tc = np.minimum(t, tk)
        x = x0 + 0.5 * a * tc**2 + a * tk * np.maximum(t - tk, 0)
        hasil.append((x, a * tc))
    return hasil
