
"""
Halaman daftar barang Lost & Found.
- /items : menampilkan semua barang
- /category/<kategori> : menampilkan barang sesuai kategori
- ?tipe=hilang atau ?tipe=ditemukan : filter jenis laporan
"""

from flask import Blueprint, render_template, request, abort

from config import get_barang
from pixel import HERO, DESA, icon

bp = Blueprint("list_page", __name__)

KATEGORI = {
    "sepatu": "Sepatu",
    "botol": "Botol",
    "kartu": "Kartu",
    "elektronik": "Elektronik",
    "pakaian": "Pakaian",
    "lainnya": "Lainnya",
}


def tebak_kategori(item):
    """Menentukan kategori barang."""

    kategori = (item.get("kategori") or "").strip().lower()

    # Samakan variasi penulisan kategori dengan nilai standar.
    alias = {
        "botol minum": "botol",
        "kartu identitas": "kartu",
        "electronics": "elektronik",
    }
    kategori = alias.get(kategori, kategori)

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


def normalisasi_jenis(item):
    """
    Form upload menyimpan 'barang hilang' / 'barang ditemukan'.
    Di halaman ini kita cuma butuh 'hilang' atau 'ditemukan'.
    """

    jenis = (item.get("jenis_laporan") or "").lower()

    return "ditemukan" if "ditemukan" in jenis else "hilang"


def get_items(kategori=None, tipe=None):
    """Mengambil barang dari Supabase, menambah info tampilan, lalu filter."""

    data = [
        dict(
            item,
            jenis=normalisasi_jenis(item),
            ikon=icon(tebak_kategori(item)),
        )
        for item in (get_barang() or [])
    ]

    if kategori:
        data = [
            item for item in data
            if tebak_kategori(item) == kategori
        ]

    if tipe:
        data = [
            item for item in data
            if item["jenis"] == tipe
        ]

    # Barang terbaru muncul lebih dahulu
    data.sort(
        key=lambda item: item.get("created_at") or "",
        reverse=True
    )

    # Barang yang sudah aman diletakkan di bawah
    data.sort(
        key=lambda item: item.get("status") is True
    )

    return data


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

    return render_template(
        "list.html",
        items=data,
        category=category,
        title=KATEGORI.get(category, "Semua barang"),
        tipe=tipe,
        hero=HERO,
        desa=DESA,
    )
