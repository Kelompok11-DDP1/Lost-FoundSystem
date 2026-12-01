
"""
Halaman daftar barang Lost & Found.
- /items : menampilkan semua barang
- /category/<kategori> : menampilkan barang sesuai kategori
- ?tipe=hilang atau ?tipe=ditemukan : filter jenis laporan
"""

from flask import Blueprint, render_template, request, abort

from pixel import icon, HERO, DESA

bp = Blueprint("list_page", __name__)

# True = gunakan data dummy untuk testing
# False = ambil data dari Supabase
USE_MOCK = True

KATEGORI = {
    "sepatu": "Sepatu",
    "botol": "Botol",
    "kartu": "Kartu",
    "elektronik": "Elektronik",
    "pakaian": "Pakaian",
    "lainnya": "Lainnya",
}

MOCK_ITEMS = [
    {
        "id": 1,
        "nama_barang": "Tumbler hijau",
        "deskripsi": "Tumbler hijau tua dengan stiker bintang.",
        "kategori": "botol",
        "jenis_laporan": "hilang",
        "lokasi": None,
        "status": False,
        "foto_url": None,
        "created_at": "2026-11-21T08:30:00",
    },
    {
        "id": 2,
        "nama_barang": "Sepatu putih Kanky",
        "deskripsi": "Sepatu putih tertinggal di lapangan.",
        "kategori": "sepatu",
        "jenis_laporan": "ditemukan",
        "lokasi": "Pos security",
        "status": False,
        "foto_url": None,
        "created_at": "2026-11-20T10:00:00",
    },
    {
        "id": 3,
        "nama_barang": "Jaket coklat",
        "deskripsi": "Jaket bomber coklat dengan tulisan di kerah.",
        "kategori": "pakaian",
        "jenis_laporan": "hilang",
        "lokasi": None,
        "status": False,
        "foto_url": None,
        "created_at": "2026-11-19T09:10:00",
    },
    {
        "id": 4,
        "nama_barang": "Dompet hitam",
        "deskripsi": "Dompet kulit hitam.",
        "kategori": "lainnya",
        "jenis_laporan": "ditemukan",
        "lokasi": "Ruang TU",
        "status": False,
        "foto_url": None,
        "created_at": "2026-11-18T13:00:00",
    },
    {
        "id": 5,
        "nama_barang": "Kartu mahasiswa",
        "deskripsi": "Kartu mahasiswa ditemukan di dekat kantin.",
        "kategori": "kartu",
        "jenis_laporan": "ditemukan",
        "lokasi": "Ruang TU",
        "status": True,
        "foto_url": None,
        "created_at": "2026-11-18T14:15:00",
    },
    {
        "id": 6,
        "nama_barang": "Earbuds putih",
        "deskripsi": "Earbuds dengan case putih.",
        "kategori": "elektronik",
        "jenis_laporan": "hilang",
        "lokasi": None,
        "status": True,
        "foto_url": None,
        "created_at": "2026-11-17T09:00:00",
    },
]


def tebak_kategori(item):
    """Tentukan kategori dari kolom kategori atau nama barang."""
    kategori = item.get("kategori")

    if kategori in KATEGORI:
        return kategori

    nama = (item.get("nama_barang") or "").lower()

    if "sepatu" in nama:
        return "sepatu"
    elif "botol" in nama or "tumbler" in nama:
        return "botol"
    elif "kartu" in nama or "ktm" in nama:
        return "kartu"
    elif "elektronik" in nama or "earbuds" in nama or "hp" in nama:
        return "elektronik"
    elif "jaket" in nama or "baju" in nama or "hoodie" in nama:
        return "pakaian"

    return "lainnya"


def get_items(kategori=None, tipe=None):
    """Ambil data barang dan urutkan berdasarkan status dan waktu."""

    if USE_MOCK:
        data = MOCK_ITEMS.copy()

        if kategori:
            data = [
                item for item in data
                if tebak_kategori(item) == kategori
            ]

        if tipe:
            data = [
                item for item in data
                if item["jenis_laporan"] == tipe
            ]

        # Barang terbaru muncul lebih dahulu
        data.sort(key=lambda item: item["created_at"], reverse=True)

        # Barang yang sudah aman diletakkan di bawah
        data.sort(key=lambda item: bool(item["status"]))

        return data

    # Supabase belum diaktifkan pada tahap testing
    raise NotImplementedError("Supabase belum dihubungkan.")


@bp.route("/items")
@bp.route("/category/<category>")
def items(category=None):
    """Menampilkan halaman list barang."""

    if category and category not in KATEGORI:
        abort(404)

    tipe = request.args.get("tipe")

    if tipe not in ("hilang", "ditemukan"):
        tipe = None

    data = get_items(category, tipe)

    # Membuat icon pixel untuk setiap barang
    for barang in data:
        barang["icon"] = icon(tebak_kategori(barang))

    return render_template(
        "list.html",
        items=data,
        category=category,
        title=KATEGORI.get(category, "Semua barang"),
        tipe=tipe,
        hero=HERO,
        desa=DESA,
    )
