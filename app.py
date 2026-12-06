import os
import re
from datetime import timedelta

from dotenv import load_dotenv
from flask import (
    Flask, render_template, request, redirect, url_for, abort, flash, session
)

load_dotenv()

from auth import bp as auth_bp, login_required, user_sekarang
from config import get_barang, tambah_barang, cari_barang
from db import ambil_barang, ubah_status
from list_page import bp as list_bp, normalisasi_jenis, tebak_kategori
from pixel import AVATAR, DESA, icon as pixel_icon

app = Flask(__name__)

#untuk menandatangani cookie login.
app.secret_key = os.getenv("SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("SECRET_KEY belum diisi di file .env")

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    PERMANENT_SESSION_LIFETIME=timedelta(days=7),
)

app.register_blueprint(list_bp)
app.register_blueprint(auth_bp)


@app.context_processor
def data_semua_halaman():
    """Variabel yang otomatis tersedia di semua template."""
    return {"user": user_sekarang(), "avatar": AVATAR, "desa": DESA, "pixel_icon": pixel_icon, "tebak_kategori": tebak_kategori}


def buat_link_wa(nomor):
    digit = re.sub(r"\D", "", nomor)

    if digit.startswith("0"):
        digit = "62" + digit[1:]
    elif digit.startswith("8"):
        digit = "62" + digit

    return f"https://wa.me/{digit}"


@app.route("/add", methods=["GET", "POST"])
@login_required
def add_item():
    if request.method == "POST":
        data = {
            "jenis_laporan": request.form["jenis_laporan"],
            "nama_barang": request.form["nama_barang"],
            "kategori": request.form["kategori"],
            "lokasi": request.form["lokasi"],
            "deskripsi": request.form["deskripsi"],
            "kontak": buat_link_wa(request.form["kontak"]),
            "status": False,
            "user_id": session["user_id"],
        }

        tambah_barang(data, request.files.get("foto"))

        return redirect(url_for("index"))

    return render_template("add_item.html")

@app.route("/")
def index():
    keyword = request.args.get("search", "").strip()

    if keyword:
        barang = cari_barang(keyword)
    else:
        barang = get_barang()

    return render_template(
        "index.html",
        barang=barang,
        keyword=keyword,
    )

@app.route("/item/<item_id>")
@login_required
def detail_item(item_id):
    """Halaman lengkap satu barang. Wajib login."""
    item = ambil_barang(item_id)

    if not item:
        abort(404)

    user = user_sekarang()

    return render_template(
        "detail.html",
        item=dict(item, jenis=normalisasi_jenis(item)),
        pemilik=item.get("user_id") == user["id"],
    )

@app.route("/item/<item_id>/status", methods=["POST"])
@login_required
def ganti_status(item_id):
    """Tandai barang sudah kembali ke pemiliknya. Hanya yang upload."""
    item = ambil_barang(item_id)

    if not item:
        abort(404)

    if item.get("user_id") != session["user_id"]:
        abort(403)

    kembali = request.form.get("status") == "1"
    ubah_status(item_id, kembali)

    if kembali:
        flash("Mantap! Barang ditandai sudah kembali ke pemiliknya.", "ok")
    else:
        flash("Status dikembalikan: barang belum kembali.", "info")

    return redirect(url_for("detail_item", item_id=item_id))

if __name__ == "__main__":
    app.run(debug=True, port=5001)