import json
import math
from typing import Any

NAMA_FILE_DATA = "data.json"


def data_awal_keuangan() -> list[dict[str, Any]]:
    """Menyediakan minimal 10 data transaksi awal yang realistis."""
    return [
        {"id": 1, "tanggal": "2026-12-01", "jenis": "Pemasukan", "kategori": "Uang Jajan", "nominal": 150000, "catatan": "Uang jajan mingguan"},
        {"id": 2, "tanggal": "2026-12-01", "jenis": "Pengeluaran", "kategori": "Makanan", "nominal": 25000, "catatan": "Nasi goreng kantin"},
        {"id": 3, "tanggal": "2026-12-02", "jenis": "Pengeluaran", "kategori": "Transportasi", "nominal": 12000, "catatan": "Ongkos angkot"},
        {"id": 4, "tanggal": "2026-12-02", "jenis": "Pengeluaran", "kategori": "Alat Tulis", "nominal": 18000, "catatan": "Pulpen & binder"},
        {"id": 5, "tanggal": "2026-12-03", "jenis": "Pemasukan", "kategori": "Freelance/Jasa", "nominal": 100000, "catatan": "Bantu edit poster kelas"},
        {"id": 6, "tanggal": "2026-12-03", "jenis": "Pengeluaran", "kategori": "Makanan", "nominal": 30000, "catatan": "Bakso & es teh"},
        {"id": 7, "tanggal": "2026-12-04", "jenis": "Pengeluaran", "kategori": "Hiburan", "nominal": 35000, "catatan": "Tiket main game"},
        {"id": 8, "tanggal": "2026-12-05", "jenis": "Pengeluaran", "kategori": "Makanan", "nominal": 22000, "catatan": "Roti & susu"},
        {"id": 9, "tanggal": "2026-12-06", "jenis": "Pengeluaran", "kategori": "Transportasi", "nominal": 15000, "catatan": "Ojek online"},
        {"id": 10, "tanggal": "2026-12-07", "jenis": "Pemasukan", "kategori": "Tabungan/Bonus", "nominal": 50000, "catatan": "Sisa uang kegiatan"},
        {"id": 11, "tanggal": "2026-12-08", "jenis": "Pengeluaran", "kategori": "Lainnya", "nominal": 20000, "catatan": "Fotokopi materi"},
    ]


def validasi_transaksi(tanggal: str, jenis: str, kategori: str, nominal: float, catatan: str) -> str | None:
    """Validasi input agar tidak kosong, tidak negatif, dan jenis/kategori valid."""
    if not tanggal or not tanggal.strip():
        return "Tanggal wajib diisi."
    if jenis not in ("Pemasukan", "Pengeluaran"):
        return "Jenis transaksi harus Pemasukan atau Pengeluaran."
    if not kategori or not kategori.strip():
        return "Kategori wajib dipilih atau diisi."
    if nominal is None or nominal <= 0:
        return "Nominal harus lebih besar dari 0 (tidak boleh negatif atau nol)."
    if len(catatan.strip()) > 120:
        return "Catatan maksimal 120 karakter."
    return None


def tambah_transaksi(
    data: list[dict[str, Any]],
    tanggal: str,
    jenis: str,
    kategori: str,
    nominal: float,
    catatan: str,
) -> tuple[bool, str]:
    """Menambah transaksi baru ke daftar data."""
    error = validasi_transaksi(tanggal, jenis, kategori, nominal, catatan)
    if error:
        return False, error

    next_id = max([item["id"] for item in data], default=0) + 1
    item_baru = {
        "id": next_id,
        "tanggal": tanggal.strip(),
        "jenis": jenis,
        "kategori": kategori.strip(),
        "nominal": float(nominal),
        "catatan": catatan.strip() if catatan.strip() else "-",
    }
    data.append(item_baru)
    return True, f"Transaksi #{next_id} berhasil ditambahkan."


def ubah_transaksi(
    data: list[dict[str, Any]],
    item_id: int,
    tanggal: str,
    jenis: str,
    kategori: str,
    nominal: float,
    catatan: str,
) -> tuple[bool, str]:
    """Mengubah data transaksi berdasarkan ID."""
    error = validasi_transaksi(tanggal, jenis, kategori, nominal, catatan)
    if error:
        return False, error

    for item in data:
        if item["id"] == item_id:
            item["tanggal"] = tanggal.strip()
            item["jenis"] = jenis
            item["kategori"] = kategori.strip()
            item["nominal"] = float(nominal)
            item["catatan"] = catatan.strip() if catatan.strip() else "-"
            return True, f"Transaksi #{item_id} berhasil diperbarui."
    return False, f"Data dengan ID #{item_id} tidak ditemukan."


def hapus_transaksi(data: list[dict[str, Any]], item_id: int) -> tuple[bool, str]:
    """Menghapus transaksi berdasarkan ID."""
    for idx, item in enumerate(data):
        if item["id"] == item_id:
            data.pop(idx)
            return True, f"Transaksi #{item_id} berhasil dihapus."
    return False, f"Data dengan ID #{item_id} tidak ditemukan."


def cari_dan_filter_transaksi(
    data: list[dict[str, Any]],
    kata_kunci: str = "",
    jenis_filter: str = "Semua",
    kategori_filter: str = "Semua",
) -> list[dict[str, Any]]:
    """Mencari (case-insensitive) dan memfilter transaksi berdasarkan jenis & kategori."""
    keyword = kata_kunci.strip().lower()
    hasil = []
    for item in data:
        cocok_jenis = jenis_filter == "Semua" or item["jenis"] == jenis_filter
        cocok_kategori = kategori_filter == "Semua" or item["kategori"].lower() == kategori_filter.lower()
        teks_cari = f"{item['id']} {item['tanggal']} {item['jenis']} {item['kategori']} {item['catatan']} {item['nominal']}".lower()
        cocok_kata = keyword == "" or keyword in teks_cari

        if cocok_jenis and cocok_kategori and cocok_kata:
            hasil.append(item)
    return hasil


def hitung_ringkasan_keuangan(data: list[dict[str, Any]]) -> dict[str, Any]:
    """Menghitung total pemasukan, pengeluaran, saldo, dan pengeluaran per kategori."""
    total_pemasukan = sum(x["nominal"] for x in data if x["jenis"] == "Pemasukan")
    total_pengeluaran = sum(x["nominal"] for x in data if x["jenis"] == "Pengeluaran")
    saldo = total_pemasukan - total_pengeluaran

    per_kategori: dict[str, float] = {}
    for x in data:
        if x["jenis"] == "Pengeluaran":
            kat = x["kategori"]
            per_kategori[kat] = per_kategori.get(kat, 0.0) + float(x["nominal"])

    return {
        "total_pemasukan": total_pemasukan,
        "total_pengeluaran": total_pengeluaran,
        "saldo": saldo,
        "pengeluaran_per_kategori": per_kategori,
    }


def cek_budget_alert(pengeluaran_per_kategori: dict[str, float], batas_anggaran: dict[str, float]) -> list[str]:
    """Mengembalikan daftar peringatan jika pengeluaran kategori melewati batas anggaran."""
    peringatan = []
    for kategori, batas in batas_anggaran.items():
        if batas <= 0:
            continue
        terpakai = pengeluaran_per_kategori.get(kategori, 0.0)
        if terpakai > batas:
            kelebihan = terpakai - batas
            peringatan.append(
                f"Kategori **{kategori}** melewati batas anggaran Rp{batas:,.0f} "
                f"(terpakai Rp{terpakai:,.0f}, lebih Rp{kelebihan:,.0f})."
            )
    return peringatan


def hitung_estimasi_tabungan(
    saldo_saat_ini: float,
    target_tabungan: float,
    setoran_rutin: float,
    satuan_periode: str = "Mingguan",
) -> dict[str, Any]:
    """Menghitung sisa target dan estimasi jumlah periode beserta perkiraan waktunya."""
    if target_tabungan <= 0:
        return {"valid": False, "pesan": "Target tabungan harus lebih dari 0."}

    sisa = max(0.0, target_tabungan - saldo_saat_ini)
    persentase = min(100.0, max(0.0, (saldo_saat_ini / target_tabungan) * 100))

    if sisa == 0:
        return {
            "valid": True,
            "sisa": 0.0,
            "persentase": 100.0,
            "periode_dibutuhkan": 0,
            "pesan": "Selamat! Target tabungan sudah tercapai.",
        }

    if setoran_rutin <= 0:
        return {
            "valid": True,
            "sisa": sisa,
            "persentase": persentase,
            "periode_dibutuhkan": None,
            "pesan": f"Sisa tabungan Rp{sisa:,.0f}. Isi setoran rutin > 0 untuk menghitung estimasi waktu.",
        }

    periode = math.ceil(sisa / setoran_rutin)
    label_bawah = satuan_periode.lower()

    if satuan_periode == "Harian":
        estimasi_waktu = f"sekitar **{periode} hari**"
    elif satuan_periode == "Mingguan":
        estimasi_waktu = f"sekitar **{periode} minggu** ({periode * 7} hari)"
    else:
        estimasi_waktu = f"sekitar **{periode} bulan** ({periode * 30} hari)"

    return {
        "valid": True,
        "sisa": sisa,
        "persentase": persentase,
        "periode_dibutuhkan": periode,
        "pesan": (
            f"Butuh **{periode} periode {label_bawah}** "
            f"(masing-masing Rp{setoran_rutin:,.0f}) — {estimasi_waktu} — "
            f"untuk menutup sisa Rp{sisa:,.0f}."
        ),
    }


def simpan_data_keuangan(data: list[dict[str, Any]], filepath: str = NAMA_FILE_DATA) -> None:
    """Menyimpan seluruh data transaksi ke file JSON secara permanen."""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def muat_data_keuangan(filepath: str = NAMA_FILE_DATA) -> list[dict[str, Any]]:
    """Memuat data dari file JSON; jika belum ada atau rusak, buat dari data awal."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list) and len(data) > 0:
            return data
    except (FileNotFoundError, json.JSONDecodeError):
        pass

    data_awal = data_awal_keuangan()
    simpan_data_keuangan(data_awal, filepath)
    return data_awal
