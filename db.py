"""
Koneksi ke Supabase + fungsi kecil untuk akun dan barang.

Yang dipakai dari .env:
  SUPABASE_URL          -> alamat project (sama seperti yang sudah kamu pakai)
  SUPABASE_SERVICE_KEY  -> kunci "service_role" (Project Settings > API)
Kalau SUPABASE_SERVICE_KEY belum ada, dipakai SUPABASE_KEY, lalu terakhir
koneksi dari config.py (kalau di sana namanya `supabase`).

PENTING: service_role key hanya boleh ada di server (.env). Jangan
dimasukkan ke HTML/JavaScript dan jangan di-commit ke Git.
"""

import os

from dotenv import load_dotenv

load_dotenv()

_url = os.getenv("SUPABASE_URL")
_key = os.getenv("SUPABASE_SERVICE_KEY") or os.getenv("SUPABASE_KEY")

if _url and _key:
    from supabase import create_client

    supabase = create_client(_url, _key)
else:
    from config import supabase  # koneksi lama kamu


# ---------- akun ----------

def cari_user(username):
    """Ambil satu akun berdasarkan username (atau None)."""
    res = (
        supabase.table("user")
        .select("*")
        .eq("username", username)
        .limit(1)
        .execute()
    )
    return res.data[0] if res.data else None


def buat_user(username, hash_password):
    """Simpan akun baru. Kolom `pass` berisi HASH, bukan password asli."""
    res = (
        supabase.table("user")
        .insert({"username": username, "pass": hash_password})
        .execute()
    )
    return res.data[0]


# ---------- barang ----------

def ambil_barang(item_id):
    """Ambil satu barang lengkap (termasuk kontak) berdasarkan id."""
    res = (
        supabase.table("items")
        .select("*")
        .eq("id", item_id)
        .limit(1)
        .execute()
    )
    return res.data[0] if res.data else None


def ubah_status(item_id, status):
    """status True = barang sudah kembali ke pemiliknya."""
    (
        supabase.table("items")
        .update({"status": status})
        .eq("id", item_id)
        .execute()
    )