"""NEWTON'S LAW SIMULATOR - jalankan dengan: streamlit run app.py"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle
import streamlit as st
import streamlit.components.v1 as components
from fisika import hitung_gerak, hitung_aksi_reaksi

st.set_page_config(page_title="Newton's Law Simulator", layout="wide")
st.title("NEWTON'S LAW SIMULATOR")
st.caption("Simulasi Interaktif Gaya dan Gerak Benda Berdasarkan Hukum Newton I, II, dan III")

PLANET = {"Bumi": 9.8, "Bulan": 1.62, "Mars": 3.72, "Jupiter": 24.79, "Isi sendiri": 9.8}

def animasi(t, daftar_x, label, panah):
    """Animasi balok. daftar_x: posisi tiap balok; panah(i): [(balok, dx, dy, warna, teks)]."""
    semua = np.concatenate(daftar_x)
    rentang = max(np.ptp(semua), 10)
    lebar = rentang * 0.08
    fig, ax = plt.subplots(figsize=(9, 3.8))
    def gambar(i):
        ax.clear()
        ax.set_xlim(semua.min() - rentang * .3, semua.max() + rentang * .3)
        ax.set_ylim(-.5, 3.5)
        ax.set_yticks([])
        ax.set_xlabel("posisi (m)")
        ax.axhline(0, color="saddlebrown", lw=4)
        ax.set_title(f"t = {t[i]:.2f} s")
        for x, nama, warna in zip(daftar_x, label, ["#4f8fc0", "#c0784f"]):
            ax.add_patch(Rectangle((x[i] - lebar / 2, 0), lebar, 1, color=warna))
            ax.text(x[i], .5, nama, ha="center", va="center", color="white")
        for b, dx, dy, warna, teks in panah(i):
            if abs(dx) + abs(dy) < 1e-9:
                continue
            awal = (daftar_x[b][i], 1 if dy > 0 else .5)
            ujung = (awal[0] + dx * rentang * .22, awal[1] + dy)
            ax.annotate("", xy=ujung, xytext=awal, arrowprops=dict(color=warna, width=3, headwidth=10))
            ax.text(ujung[0], ujung[1] + .12, teks, color=warna, ha="center", fontsize=9)
    anim = FuncAnimation(fig, gambar, frames=len(t), interval=max(40, 1000 * t[-1] / len(t)))
    with st.spinner("Membuat animasi..."):
        components.html(anim.to_jshtml(default_mode="once"), height=520, scrolling=True)
    plt.close(fig)

def grafik(t, data):
    """Grafik posisi dan kecepatan terhadap waktu."""
    for kolom, judul, ylabel, i in zip(st.columns(2), ["Posisi", "Kecepatan"], ["x (m)", "v (m/s)"], [0, 1]):
        fig, ax = plt.subplots()
        for nama, nilai in data.items():
            ax.plot(t, nilai[i], label=nama)
        ax.set(title=f"{judul} terhadap waktu", xlabel="t (s)", ylabel=ylabel)
        ax.grid(alpha=.3)
        ax.legend()
        kolom.pyplot(fig)
        plt.close(fig)

mode = st.sidebar.radio("Pilih hukum", ["Hukum I Newton", "Hukum II Newton", "Hukum III Newton"])

# ---------- INPUT ----------
if mode != "Hukum III Newton":
    st.info("**Hukum I:** jika ΣF = 0, benda diam tetap diam dan benda bergerak tetap lurus beraturan."
            if mode == "Hukum I Newton" else "**Hukum II:** percepatan a = ΣF / m.")
    m = st.sidebar.number_input("Massa (kg)", value=5.0)
    planet = st.sidebar.selectbox("Lokasi", list(PLANET))
    g = st.sidebar.number_input("Gravitasi (m/s²)", value=PLANET[planet], disabled=planet != "Isi sendiri")
    mu_s = st.sidebar.number_input("Koefisien gesek statis (μs)", value=0.5)
    mu_k = st.sidebar.number_input("Koefisien gesek kinetis (μk)", value=0.3)
    v0 = st.sidebar.number_input("Kecepatan awal (m/s, + ke kanan)", value=0.0 if mode == "Hukum II Newton" else 5.0)
    T = st.sidebar.number_input("Waktu simulasi (s)", value=4.0, max_value=600.0)
    if mode == "Hukum II Newton":
        besar = st.sidebar.number_input("Besar gaya (N)", value=40.0)
        arah = st.sidebar.radio("Jenis gaya", ["Tarik ke kanan", "Dorong ke kiri"])
    dt = st.sidebar.number_input("Interval tabel (s)", value=0.5)
    valid = m > 0 and g > 0 and T > 0 and dt >= T / 1000 and 0 <= mu_k <= mu_s
    if mode == "Hukum II Newton":
        valid = valid and besar >= 0
    pesan = "Syarat: massa, g, waktu > 0; gaya ≥ 0; 0 ≤ μk ≤ μs; interval ≥ waktu/1000."
else:
    st.info("**Hukum III:** F aksi = −F reaksi. Keduanya bekerja pada **dua benda berbeda**, sehingga tidak saling meniadakan.")
    st.write("Skenario: dua astronaut yang mula-mula diam saling mendorong (tanpa gesekan).")
    m1 = st.sidebar.number_input("Massa A (kg)", value=60.0)
    m2 = st.sidebar.number_input("Massa B (kg)", value=90.0)
    F = st.sidebar.number_input("Gaya dorong (N)", value=120.0)
    tk = st.sidebar.number_input("Lama kontak (s)", value=1.0)
    T = st.sidebar.number_input("Waktu simulasi (s)", value=4.0, max_value=600.0)
    valid = m1 > 0 and m2 > 0 and F >= 0 and tk > 0 and T > 0
    pesan = "Syarat: massa, lama kontak, waktu > 0; gaya ≥ 0."

# Setelah tombol pertama ditekan, hasil ikut berubah saat input diubah
if st.sidebar.button("SIMULASIKAN", type="primary"):
    st.session_state.mulai = True
if not st.session_state.get("mulai"):
    st.stop()
if not valid:
    st.error(pesan)
    st.stop()

t = np.linspace(0, T, 60)

# ---------- HUKUM III ----------
if mode == "Hukum III Newton":
    A, B = hitung_aksi_reaksi(m1, m2, F, tk, t)
    st.subheader("Data dan perhitungan")
    st.write(f"Input: mA = {m1} kg, mB = {m2} kg, F = {F} N, kontak = {tk} s, t = {T} s")
    st.latex(rf"F_{{B\to A}}=-{F}\ N,\quad F_{{A\to B}}=+{F}\ N")
    st.latex(rf"a_A=\frac{{-F}}{{m_A}}={-F/m1:.3f},\quad a_B=\frac{{F}}{{m_B}}={F/m2:.3f}\ m/s^2")
    st.write("Selama kontak: v = a·t, x = x₀ + ½a·t². Setelah lepas: v tetap (Hukum I).")
    k = st.columns(4)
    k[0].metric("v akhir A", f"{A[1][-1]:.2f} m/s")
    k[1].metric("v akhir B", f"{B[1][-1]:.2f} m/s")
    k[2].metric("Perpindahan A", f"{A[0][-1] - A[0][0]:.2f} m")
    k[3].metric("Perpindahan B", f"{B[0][-1] - B[0][0]:.2f} m")
    def panah(i):
        f = 1 if t[i] <= tk and F > 0 else 0
        return [(0, -f, 0, "red", f"F pada A = {F:.0f} N"), (1, f, 0, "green", f"F pada B = {F:.0f} N")]
    animasi(t, [A[0], B[0]], ["A", "B"], panah)
    grafik(t, {"A": A, "B": B})
    st.success(f"Kesimpulan: besar gaya sama, arah berlawanan. Benda bermassa lebih kecil mendapat percepatan lebih besar. "
               f"Momentum total akhir = {m1*A[1][-1] + m2*B[1][-1]:.3f} kg·m/s (kekal, sama dengan nol).")
    st.stop()

# ---------- HUKUM I dan II ----------
if mode == "Hukum II Newton":
    F = besar if arah == "Tarik ke kanan" else -besar
else:
    F = float(np.sign(v0)) * mu_k * m * g   # gaya penyeimbang gesekan, sehingga ΣF = 0

h = hitung_gerak(m, F, mu_s, mu_k, v0, g, t)
awal = h["fase"][0]
N, f, a = h["N"], awal["gesek"], awal["a"]

st.subheader("Data input")
st.write(f"m = {m} kg, F = {F:.2f} N, μs = {mu_s}, μk = {mu_k}, v₀ = {v0} m/s, g = {g} m/s², t = {T} s")

st.subheader("Langkah perhitungan")
st.markdown("**1. Gaya normal** (bidang datar, gaya horizontal)")
st.latex(rf"N=mg={m}\times{g}={N:.2f}\ N")
st.markdown("**2. Batas gesek statis dan gesek kinetis**")
st.latex(rf"f_{{s,max}}=\mu_sN={mu_s*N:.2f}\ N,\quad f_k=\mu_kN={mu_k*N:.2f}\ N")
st.markdown("**3. Kondisi awal dan gaya gesek**")
if v0 != 0:
    st.write("Benda sudah bergerak, sehingga gesek kinetis melawan arah kecepatan.")
elif abs(F) <= mu_s * N:
    st.write("|F| ≤ fs,max: benda tetap diam, gesek statis sama besar dan berlawanan dengan F.")
else:
    st.write("|F| > fs,max: benda mulai bergerak, selanjutnya berlaku gesek kinetis.")
st.markdown("**4. Resultan gaya dan percepatan** (tanda − berarti ke kiri)")
st.latex(rf"\Sigma F=F+f=({F:.2f})+({f:.2f})={F+f:.2f}\ N")
st.latex(rf"a=\Sigma F/m={a:.3f}\ m/s^2")
st.markdown("**5. Kecepatan dan posisi tiap fase:** v = v₀ + at, x = x₀ + v₀t + ½at²")
for n, p in enumerate(h["fase"], 1):
    st.write(f"Fase {n}, mulai t = {p['t']:.3f} s: v₀ = {p['v']:.3f} m/s, x₀ = {p['x']:.3f} m, "
             f"gesek = {p['gesek']:.2f} N, a = {p['a']:.3f} m/s²")

st.subheader("Dashboard hasil")
x, v = h["x"], h["v"]
k = st.columns(4)
k[0].metric("Gaya normal", f"{N:.2f} N")
k[1].metric("Gaya gesek awal", f"{abs(f):.2f} N")
k[2].metric("Resultan awal", f"{F+f:.2f} N")
k[3].metric("Percepatan awal", f"{a:.2f} m/s²")
k = st.columns(4)
k[0].metric("Kecepatan akhir", f"{v[-1]:.2f} m/s")
k[1].metric("Perpindahan", f"{x[-1]:.2f} m")
k[2].metric("Jarak tempuh", f"{h['jarak']:.2f} m")
k[3].metric("Gesek akhir", f"{abs(h['gesek'][-1]):.2f} N")

skala = max(abs(F), np.abs(h["gesek"]).max(), N)
def panah(i):
    ges = h["gesek"][i]
    return [(0, F / skala, 0, "red", f"F = {abs(F):.1f} N"),
            (0, ges / skala, 0, "darkorange", f"f = {abs(ges):.1f} N"),
            (0, 0, 1.6, "green", f"N = {N:.1f} N"),
            (0, 0, -.9, "purple", "w = mg")]
animasi(t, [x], [f"{m:g} kg"], panah)
grafik(t, {"balok": (x, v)})

st.subheader("Posisi tiap interval")
tt = np.append(np.arange(0, T, dt), T)
ht = hitung_gerak(m, F, mu_s, mu_k, v0, g, tt)
st.dataframe({"t (s)": tt.round(3), "x (m)": ht["x"].round(3), "v (m/s)": ht["v"].round(3)})

# Kesimpulan otomatis
if len(h["fase"]) > 1:
    teks = f"Benda diperlambat hingga berhenti sesaat pada t = {h['fase'][1]['t']:.2f} s, lalu "
    teks += "tetap diam." if h["fase"][1]["a"] == 0 else "berbalik arah karena F melebihi gesek statis maksimum."
elif a == 0:
    teks = "ΣF = 0, benda tetap diam." if v0 == 0 else "ΣF = 0, benda bergerak lurus beraturan."
else:
    teks = f"ΣF tidak nol, sehingga kecepatan berubah dengan percepatan {a:.2f} m/s²."
st.success("Kesimpulan: " + teks)
