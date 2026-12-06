import os
import uuid
import difflib
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.environ["SUPABASE_URL"]
key = (
    os.getenv("SUPABASE_SERVICE_KEY")
    or os.environ["SUPABASE_PUBLISHABLE_KEY"]
)

supabase = create_client(url, key)


def get_barang():
    respons = supabase.table("items").select("*").execute()
    return respons.data


def tambah_barang(data, foto):
    foto_url = None

    if foto and foto.filename:
        ekstensi = foto.filename.rsplit(".", 1)[-1].lower()
        nama_file = f"{uuid.uuid4()}.{ekstensi}"

        supabase.storage.from_("item-photos").upload(
            nama_file,
            foto.read(),
            {"content-type": foto.mimetype},
        )
        foto_url = supabase.storage.from_("item-photos").get_public_url(nama_file)

    data["foto_url"] = foto_url
    return supabase.table("items").insert(data).execute().data

def _normalisasi_teks(teks):
    """Menyamakan format teks agar pencarian lebih fleksibel."""
    return " ".join(
        "".join(huruf for huruf in kata.lower() if huruf.isalnum())
        for kata in str(teks or "").split()
    )


# Kata-kata yang sering dipakai bergantian untuk menyebut barang serupa.
# Pencarian tetap memakai data asli; daftar ini hanya membantu menemukan kecocokan.
SINONIM_PENCARIAN = {
    "earphone": {"earphone", "earpod", "airpod", "airpods", "earbud", "earbuds", "headset"},
    "earpod": {"earphone", "earpod", "airpod", "airpods", "earbud", "earbuds", "headset"},
    "airpod": {"earphone", "earpod", "airpod", "airpods", "earbud", "earbuds", "headset"},
    "airpods": {"earphone", "earpod", "airpod", "airpods", "earbud", "earbuds", "headset"},
    "earbud": {"earphone", "earpod", "airpod", "airpods", "earbud", "earbuds", "headset"},
    "earbuds": {"earphone", "earpod", "airpod", "airpods", "earbud", "earbuds", "headset"},
    "headset": {"earphone", "earpod", "airpod", "airpods", "earbud", "earbuds", "headset"},
    "hp": {"hp", "handphone", "ponsel", "smartphone", "telepon"},
    "handphone": {"hp", "handphone", "ponsel", "smartphone", "telepon"},
    "ponsel": {"hp", "handphone", "ponsel", "smartphone", "telepon"},
    "smartphone": {"hp", "handphone", "ponsel", "smartphone", "telepon"},
    "dompet": {"dompet", "wallet"},
    "wallet": {"dompet", "wallet"},
    "botol": {"botol", "tumbler", "termos"},
    "tumbler": {"botol", "tumbler", "termos"},
    "sepatu": {"sepatu", "sneakers", "sneaker", "shoes"},
    "sneakers": {"sepatu", "sneakers", "sneaker", "shoes"},
    "sneaker": {"sepatu", "sneakers", "sneaker", "shoes"},
}


def cari_barang(keyword):
    """Mencari barang dari nama, deskripsi, dan kategori dengan toleransi sinonim/typo."""
    query = _normalisasi_teks(keyword)
    if not query:
        return get_barang()

    kata_query = query.split()
    variasi = set(kata_query)
    for kata in kata_query:
        variasi.update(SINONIM_PENCARIAN.get(kata, {kata}))

    semua_barang = get_barang()
    hasil = []

    for item in semua_barang:
        nama = _normalisasi_teks(item.get("nama_barang"))
        deskripsi = _normalisasi_teks(item.get("deskripsi"))
        kategori = _normalisasi_teks(item.get("kategori"))
        teks = f"{nama} {deskripsi} {kategori}"
        kata_teks = teks.split()

        skor = 0

        # Prioritaskan kecocokan nama, lalu kategori, lalu deskripsi.
        for variasi_kata in variasi:
            if variasi_kata in nama.split():
                skor = max(skor, 100)
            elif variasi_kata in kategori.split():
                skor = max(skor, 85)
            elif variasi_kata in deskripsi.split():
                skor = max(skor, 70)
            elif variasi_kata in nama:
                skor = max(skor, 65)
            elif variasi_kata in teks:
                skor = max(skor, 50)

        # Toleransi typo ringan, misalnya "earphne" untuk "earphone".
        if skor == 0:
            for q in kata_query:
                if len(q) < 4:
                    continue
                kemiripan_terbaik = max(
                    (difflib.SequenceMatcher(None, q, kata).ratio() for kata in kata_teks),
                    default=0,
                )
                if kemiripan_terbaik >= 0.78:
                    skor = max(skor, 40)

        if skor:
            hasil.append((skor, item))

    # Hasil paling relevan ditampilkan lebih dulu.
    hasil.sort(key=lambda pasangan: pasangan[0], reverse=True)
    return [item for _, item in hasil]

def filter_by_kategori(kategori):
    keyword = kategori.strip()

    if not keyword:
        return get_barang()

    respons = (
        supabase.table("items")
        .select("*")
        .or_(
            f"kategori.ilike.{kategori}"
        )
        .execute()
    )
    return respons.data


def get_barang_by_id(item_id):
    """Mengambil satu barang dari tabel items berdasarkan ID."""
    respons = (
        supabase.table("items")
        .select("*")
        .eq("id", item_id)
        .limit(1)
        .execute()
    )
    return respons.data[0] if respons.data else None
