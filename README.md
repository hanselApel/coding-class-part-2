# 💰 Pengelola Keuangan & Target Tabungan

Aplikasi web interaktif berbasis **Python** dan **Streamlit** untuk membantu mencatat pemasukan dan pengeluaran harian, memantau batas anggaran (*budget alert*), serta menghitung estimasi pencapaian target tabungan.

---

## 🎯 Rumusan Masalah

> **Aplikasi ini dibuat untuk** siswa/pelajar **yang mengalami masalah** sulit mengontrol pengeluaran harian dan memperkirakan kapan target tabungan mereka dapat tercapai.

---

## ✨ Fitur Utama

1. **Pencatatan Transaksi (CRUD + Validasi):** Menambah, melihat, mengubah, dan menghapus catatan pemasukan maupun pengeluaran dengan validasi input (menolak input kosong dan nominal negatif/nol).
2. **Pencarian & Filter Dinamis:** Mencari transaksi berdasarkan kata kunci (tidak sensitif huruf besar/kecil) serta memfilter berdasarkan jenis transaksi dan kategori.
3. **Budget Alert Otomatis:** Memberikan peringatan otomatis (`st.warning`) jika total pengeluaran suatu kategori melewati batas anggaran yang telah ditetapkan.
4. **Estimasi Target Tabungan:** Menghitung sisa nominal tabungan, menampilkan *progress bar*, serta memperkirakan jumlah periode setoran rutin yang dibutuhkan untuk mencapai target.
5. **Visualisasi Dashboard & Ekspor Data:** Menampilkan ringkasan metrik keuangan (`st.metric`), grafik pengeluaran per kategori (`st.bar_chart`), penyimpanan lokal (`data.json`), serta tombol unduh laporan dalam format `.csv`.

---

## 📁 Struktur Folder Proyek

```text
capstone-keuangan/
├── app.py              # Antarmuka pengguna Streamlit (tab, input, metrik, grafik, session_state)
├── logic.py            # Fungsi logika murni Python (CRUD, validasi, filter, budget alert, estimasi)
├── data.json           # Penyimpanan data transaksi awal & perubahan data lokal (opsional/otomatis dibuat)
├── requirements.txt    # Daftar library Python yang dibutuhkan (streamlit)
└── README.md           # Dokumentasi proyek, cara menjalankan, dan catatan AI Log pribadi
```

---

## 🚀 Cara Menjalankan Aplikasi

### 1. Menjalankan Secara Lokal (VS Code / Terminal)
1. Pastikan Python sudah terinstal di perangkatmu.
2. Buka terminal di dalam folder proyek, lalu instal library yang diperlukan:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan aplikasi Streamlit:
   ```bash
   streamlit run app.py
   ```
4. Buka tautan lokal yang muncul di terminal (biasanya `http://localhost:8501`) pada browser.

### 2. Menjalankan Secara Online (Streamlit Community Cloud)
1. Unggah `app.py`, `logic.py`, `requirements.txt`, dan `README.md` ke repositori GitHub.
2. Masuk ke [share.streamlit.io](https://share.streamlit.io), hubungkan repositori GitHub, dan atur **Main file path** ke `app.py`.
3. Klik **Deploy** untuk membuka aplikasi melalui tautan `*.streamlit.app`.

---

## 🤖 Catatan AI Log Pribadi

Sesuai ketentuan panduan Capstone Project, berikut dokumentasi penggunaan asisten AI selama pengembangan aplikasi:

1. **Catatan 1 — Perancangan Struktur Proyek & Pemisahan Kode (`app.py` dan `logic.py`)**
   * **Prompt Utama:** *"Buatkan kerangka aplikasi web Streamlit untuk Pengelola Keuangan & Target Tabungan dengan pemisahan file `app.py` dan `logic.py` sesuai kriteria wajib capstone."*
   * **Bagian yang Dibantu AI:** Membantu menyusun struktur fungsi modular di `logic.py` (CRUD, pencarian/filter, *budget alert*, dan estimasi tabungan) serta tata letak 3 tab utama di `app.py`.
   * **Penyesuaian Sendiri:** Menyesuaikan kategori transaksi dan nominal data awal agar relevan dengan kebutuhan uang jajan pelajar sehari-hari.

2. **Catatan 2 — Penanganan Penyimpanan Data Saat Halaman Di-refresh**
   * **Prompt Utama:** *"Bagaimana cara memperbaiki agar data transaksi tidak hilang kembali ke awal saat halaman browser di-refresh?"*
   * **Bagian yang Dibantu AI:** Menambahkan fungsi `muat_data_keuangan()` dan `simpan_data_keuangan()` menggunakan modul `json` (`with open`) di `logic.py` untuk melengkapi `st.session_state`.
   * **Penyesuaian Sendiri:** Menguji alur tambah, ubah, dan hapus data lalu melakukan *refresh* browser untuk memastikan data tetap tersimpan dan fitur ekspor `.csv` berjalan lancar.

3. **Catatan 3 — Deployment ke GitHub & Streamlit Community Cloud**
   * **Prompt Utama:** *"Bagaimana cara upload file proyek ke GitHub dan mengaturnya di halaman Deploy Streamlit Cloud?"*
   * **Bagian yang Dibantu AI:** Memandu penamaan file yang tepat (`app.py`, `logic.py`, `requirements.txt` tanpa ekstensi `.txt` ganda) dan pengaturan kolom **Main file path** di `share.streamlit.io`.
   * **Penyesuaian Sendiri:** Merapikan repositori GitHub (`hanselApel/Coding-after-class`), memastikan seluruh file berada di *branch* `main`, serta menyiapkan cadangan tangkapan layar untuk Demo Day.