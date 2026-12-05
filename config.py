import os
import uuid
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

def cari_barang(keyword):

    keyword = keyword.strip()

    if not keyword:
        return get_barang()

    pola = f"%{keyword}%"

    respons = (
        supabase.table("items")
        .select("*")
        .or_(
            f"nama_barang.ilike.{pola},"
            f"deskripsi.ilike.{pola}"
        )
        .execute()
    )
    return respons.data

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
