import csv
import io
import streamlit as st
from logic import (
    cari_dan_filter_transaksi,
    cek_budget_alert,
    hapus_transaksi,
    hitung_estimasi_tabungan,
    hitung_ringkasan_keuangan,
    muat_data_keuangan,
    simpan_data_keuangan,
    tambah_transaksi,
    ubah_transaksi,
)

st.set_page_config(page_title="Pengelola Keuangan & Target Tabungan", page_icon="💰", layout="wide")

# Muat data dari data.json ke st.session_state agar bertahan antar-klik & refresh
if "transaksi" not in st.session_state:
    st.session_state.transaksi = muat_data_keuangan()

if "batas_anggaran" not in st.session_state:
    st.session_state.batas_anggaran = {
        "Makanan": 70000.0,
        "Transportasi": 30000.0,
        "Alat Tulis": 25000.0,
        "Hiburan": 30000.0,
        "Lainnya": 25000.0,
    }

st.title("💰 Pengelola Keuangan & Target Tabungan")
st.info(
    "**Rumusan Masalah:** Aplikasi ini dibuat untuk **siswa/pelajar** yang mengalami masalah "
    "**sulit mengontrol pengeluaran harian dan memperkirakan kapan target tabungan tercapai**."
)

ringkasan = hitung_ringkasan_keuangan(st.session_state.transaksi)

# Metrik Utama (minimal 2 kartu st.metric)
col_m1, col_m2, col_m3, col_m4 = st.columns(4)
col_m1.metric("Total Pemasukan", f"Rp{ringkasan['total_pemasukan']:,.0f}")
col_m2.metric("Total Pengeluaran", f"Rp{ringkasan['total_pengeluaran']:,.0f}")
col_m3.metric("Saldo Saat Ini", f"Rp{ringkasan['saldo']:,.0f}")
col_m4.metric("Jumlah Transaksi", f"{len(st.session_state.transaksi)} data")

# Budget Alert otomatis
alerts = cek_budget_alert(ringkasan["pengeluaran_per_kategori"], st.session_state.batas_anggaran)
for msg in alerts:
    st.warning(f"⚠️ Budget Alert: {msg}")

tab1, tab2, tab3 = st.tabs(["📝 Catat Transaksi (CRUD)", "🔎 Riwayat & Filter", "📊 Dashboard & Target Tabungan"])

# TAB 1: TAMBAH, UBAH, HAPUS
with tab1:
    st.subheader("Tambah Transaksi Baru")
    with st.form("form_tambah_transaksi", clear_on_submit=True):
        c1, c2 = st.columns(2)
        tanggal = c1.text_input("Tanggal (YYYY-MM-DD)", value="2026-12-10")
        jenis = c2.selectbox("Jenis Transaksi", ["Pengeluaran", "Pemasukan"])

        c3, c4 = st.columns(2)
        kategori = c3.selectbox(
            "Kategori",
            ["Makanan", "Transportasi", "Alat Tulis", "Hiburan", "Uang Jajan", "Freelance/Jasa", "Tabungan/Bonus", "Lainnya"],
        )
        nominal = c4.number_input("Nominal (Rp)", min_value=0.0, step=5000.0, value=15000.0)

        catatan = st.text_input("Catatan", placeholder="Contoh: Makan siang di kantin")
        submitted = st.form_submit_button("Simpan Transaksi")

        if submitted:
            ok, pesan = tambah_transaksi(st.session_state.transaksi, tanggal, jenis, kategori, nominal, catatan)
            if ok:
                simpan_data_keuangan(st.session_state.transaksi)
                st.success(pesan)
                st.rerun()
            else:
                st.error(pesan)

    st.divider()
    st.subheader("Ubah atau Hapus Transaksi")
    if st.session_state.transaksi:
        daftar_id = [item["id"] for item in st.session_state.transaksi]
        selected_id = st.selectbox("Pilih ID Transaksi", daftar_id)
        item_terpilih = next((x for x in st.session_state.transaksi if x["id"] == selected_id), None)

        if item_terpilih:
            with st.form("form_edit_transaksi"):
                ec1, ec2 = st.columns(2)
                e_tanggal = ec1.text_input("Edit Tanggal", value=item_terpilih["tanggal"])
                e_jenis = ec2.selectbox(
                    "Edit Jenis",
                    ["Pengeluaran", "Pemasukan"],
                    index=0 if item_terpilih["jenis"] == "Pengeluaran" else 1,
                )

                ec3, ec4 = st.columns(2)
                daftar_kat = ["Makanan", "Transportasi", "Alat Tulis", "Hiburan", "Uang Jajan", "Freelance/Jasa", "Tabungan/Bonus", "Lainnya"]
                idx_kat = daftar_kat.index(item_terpilih["kategori"]) if item_terpilih["kategori"] in daftar_kat else len(daftar_kat) - 1
                e_kategori = ec3.selectbox("Edit Kategori", daftar_kat, index=idx_kat)
                e_nominal = ec4.number_input("Edit Nominal (Rp)", min_value=0.0, step=5000.0, value=float(item_terpilih["nominal"]))

                e_catatan = st.text_input("Edit Catatan", value=item_terpilih["catatan"])
                col_btn1, col_btn2 = st.columns(2)
                simpan_edit = col_btn1.form_submit_button("Update Data")
                hapus_data = col_btn2.form_submit_button("Hapus Data")

                if simpan_edit:
                    ok, pesan = ubah_transaksi(st.session_state.transaksi, selected_id, e_tanggal, e_jenis, e_kategori, e_nominal, e_catatan)
                    if ok:
                        simpan_data_keuangan(st.session_state.transaksi)
                        st.success(pesan)
                        st.rerun()
                    else:
                        st.error(pesan)

                if hapus_data:
                    ok, pesan = hapus_transaksi(st.session_state.transaksi, selected_id)
                    if ok:
                        simpan_data_keuangan(st.session_state.transaksi)
                        st.success(pesan)
                        st.rerun()
                    else:
                        st.error(pesan)
    else:
        st.info("Belum ada data transaksi.")

# TAB 2: LIHAT, CARI, FILTER & EKSPOR
with tab2:
    st.subheader("Riwayat Transaksi (Cari & Filter)")
    fc1, fc2, fc3 = st.columns(3)
    kata_kunci = fc1.text_input("Cari Catatan / Kategori / ID", placeholder="Ketik kata kunci...")
    jenis_filter = fc2.selectbox("Filter Jenis", ["Semua", "Pemasukan", "Pengeluaran"])

    semua_kategori = sorted({x["kategori"] for x in st.session_state.transaksi})
    kategori_filter = fc3.selectbox("Filter Kategori", ["Semua"] + semua_kategori)

    hasil_filter = cari_dan_filter_transaksi(st.session_state.transaksi, kata_kunci, jenis_filter, kategori_filter)

    if hasil_filter:
        st.dataframe(hasil_filter, use_container_width=True)

        # Ekspor CSV hasil filter / seluruh data
        output_csv = io.StringIO()
        writer = csv.DictWriter(output_csv, fieldnames=["id", "tanggal", "jenis", "kategori", "nominal", "catatan"])
        writer.writeheader()
        writer.writerows(hasil_filter)

        st.download_button(
            label="⬇️ Unduh Riwayat Transaksi (.csv)",
            data=output_csv.getvalue(),
            file_name="riwayat_keuangan.csv",
            mime="text/csv",
        )
    else:
        st.warning("Data tidak ditemukan sesuai kata kunci atau filter yang dipilih.")

# TAB 3: GRAFIK & ESTIMASI TARGET TABUNGAN
with tab3:
    st.subheader("Grafik Pengeluaran per Kategori")
    pengeluaran_kat = ringkasan["pengeluaran_per_kategori"]
    if pengeluaran_kat:
        st.bar_chart(pengeluaran_kat)
    else:
        st.info("Belum ada data pengeluaran untuk ditampilkan pada grafik.")

    st.divider()
    st.subheader("Estimasi Pencapaian Target Tabungan")
    tc1, tc2, tc3 = st.columns(3)
    target_tabungan = tc1.number_input("Target Tabungan (Rp)", min_value=0.0, step=50000.0, value=650000.0)
    setoran_rutin = tc2.number_input("Rencana Setoran Rutin per Periode (Rp)", min_value=0.0, step=10000.0, value=50000.0)
    satuan_periode = tc3.selectbox("Durasi 1 Periode", ["Harian", "Mingguan", "Bulanan"], index=1)

    estimasi = hitung_estimasi_tabungan(ringkasan["saldo"], target_tabungan, setoran_rutin, satuan_periode)
    if not estimasi["valid"]:
        st.error(estimasi["pesan"])
    else:
        st.progress(estimasi["persentase"] / 100.0)
        st.write(f"Progres saat ini: **{estimasi['persentase']:.1f}%** | Sisa target: **Rp{estimasi['sisa']:,.0f}**")
        st.success(estimasi["pesan"])
