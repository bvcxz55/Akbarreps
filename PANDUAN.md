# Panduan Proyek

## 1. Konsep
Balok di bidang datar diberi gaya tarik/dorong. Program menentukan apakah balok diam, mulai bergerak, melambat, atau berbalik. Hukum III diperagakan dua astronaut yang saling mendorong.

## 2. Tujuan dan manfaat
Memahami hubungan gaya, massa, gesekan, dan gerak; melihat efek perubahan angka secara langsung; membandingkan gravitasi antarplanet.

## 3. Teori
- Hukum I: ΣF = 0 maka v tetap.
- Hukum II: ΣF = m·a.
- Hukum III: F(A→B) = −F(B→A), pada benda berbeda.
- Gaya berat w = mg; gaya normal N = mg (hanya untuk bidang datar tanpa gaya vertikal lain).
- Gesek statis: |fs| ≤ μs·N, menyesuaikan gaya luar. Gesek kinetis: fk = μk·N, melawan gerak.
- GLBB: v = v0 + at; x = x0 + v0·t + ½at². Waktu berhenti: ts = −v0/a.
- Momentum: mA·vA + mB·vB = 0 (mula-mula diam).

## 4. Alat
Python 3.10+, VS Code (atau Google Colab), browser, akun GitHub.

## 5. Library
`pip install streamlit numpy matplotlib`

## 6. Source code
`app.py` (tampilan), `fisika.py` (rumus), `requirements.txt`.

## 7. Penjelasan kode
**fisika.py**
- `kondisi`: memeriksa kecepatan dulu. Jika diam, |F| dibandingkan dengan μs·N sebelum memakai gesek kinetis.
- `hitung_gerak`: menghitung fase pertama. Jika benda berhenti sebelum waktu habis, dibuat fase kedua sehingga gesekan tidak "mendorong" benda mundur. Array NumPy menghitung x dan v untuk semua waktu. Jarak dijumlahkan per fase.
- `hitung_aksi_reaksi`: percepatan selama kontak, lalu kecepatan tetap.

**app.py**
- `import` dan `set_page_config`: memuat library dan judul.
- `PLANET`: pilihan gravitasi.
- `animasi`: menggambar balok dan panah tiap frame (`FuncAnimation`), lalu ditampilkan sebagai HTML dengan tombol putar.
- `grafik`: grafik x-t dan v-t.
- Bagian INPUT: `number_input` dan validasi.
- `session_state`: setelah tombol ditekan sekali, hasil diperbarui otomatis.
- Bagian Hukum III, lalu Hukum I dan II: langkah rumus, dashboard, animasi, tabel, kesimpulan. Pada Hukum I, F dibuat sama besar dengan gesek kinetis sehingga ΣF = 0.

## 8. Cara menjalankan
**Laptop:** letakkan semua file dalam satu folder, buka terminal di folder itu:

    pip install -r requirements.txt
    streamlit run app.py

**Google Colab:** unggah `app.py`, `fisika.py`, lalu jalankan dalam satu sel:

    !pip install -q streamlit
    !streamlit run app.py --server.headless true --server.port 8501 &>log.txt &
    !sleep 8
    from google.colab.output import eval_js
    print(eval_js("google.colab.kernel.proxyPort(8501)"))

Buka tautan yang muncul. Jika halaman tidak termuat, gunakan laptop (lebih stabil).

## 9. Contoh input dan output
m=5, F=40, μs=0.5, μk=0.3, v0=0, g=9.8, t=4:
N=49 N; fs,max=24.5 N; fk=14.7 N; ΣF=25.3 N; a=5.06 m/s²; v=20.24 m/s; x=40.48 m.

## 10. Variasi pengujian (m=5, μs=0.5, μk=0.3, g=9.8, t=4)
| Kasus | Input | Hasil yang diharapkan |
|---|---|---|
| Tetap diam | F=20, v0=0 | a=0, x=0, gesek 20 N |
| Tepat di batas | F=24.5, v0=0 | tetap diam |
| Mengerem | F=0, v0=10 | berhenti t≈3.40 s, x≈17.01 m |
| Berbalik | F=40 ke kiri, v0=10 | berhenti lalu bergerak ke kiri |
| GLB | Hukum I, v0=5 | a=0, x=20 m |
| Tidak valid | massa 0, atau μk>μs | pesan kesalahan |
| Hukum III | 60 kg, 90 kg, 120 N, 1 s | vA=−2, vB=1.33 m/s |

## 11. Membuat repository
Masuk github.com → tombol **+** → New repository → nama `newton-law-simulator` → Public → Create (jangan centang README).

## 12. Mengunggah
Cara mudah: **uploading an existing file** → seret semua file → Commit changes. Atau dengan Git:

    git init
    git add .
    git commit -m "Proyek Newton's Law Simulator"
    git branch -M main
    git remote add origin https://github.com/USERNAME/newton-law-simulator.git
    git push -u origin main

## 13. README
Lihat `README.md`; isi nama dan NIM.

## 14. Kesimpulan
Gerak ditentukan oleh resultan gaya. Percepatan sebanding dengan ΣF dan berbanding terbalik dengan massa. Gesekan statis harus dilampaui agar benda mulai bergerak.

## 15. Kemungkinan pertanyaan dosen
1. **Mengapa benda tidak bergerak padahal diberi gaya?** Gaya belum melebihi μs·N.
2. **Mengapa aksi-reaksi tidak saling meniadakan?** Bekerja pada benda berbeda.
3. **Apakah massa memengaruhi percepatan akibat gesek saja?** Tidak: a = −μk·g.
4. **Apakah gerak perlu gaya?** Tidak; yang perlu gaya adalah perubahan kecepatan.
5. **Mengapa g memengaruhi gesekan?** Karena N = mg.
6. **Metode hitungnya?** Rumus eksak GLBB per fase, bukan pendekatan numerik.
7. **Apa batasan simulasi?** Bidang datar, gaya horizontal konstan, tanpa hambatan udara.
