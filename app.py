
import re

from flask import Flask, render_template, request, redirect, url_for, abort
from list_page import bp as list_bp
from config import get_barang, get_barang_by_id, tambah_barang, cari_barang, filter_by_kategori
from config import get_barang, tambah_barang, cari_barang, filter_by_kategori
from pixel import DESA

app = Flask(__name__)
app.register_blueprint(list_bp)


def buat_link_wa(nomor):
    digit = re.sub(r"\D", "", nomor)

    if digit.startswith("0"):
        digit = "62" + digit[1:]
    elif digit.startswith("8"):
        digit = "62" + digit

    return f"https://wa.me/{digit}"


@app.route("/add", methods=["GET", "POST"])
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
        }

        tambah_barang(data, request.files.get("foto"))

        return redirect(url_for("index"))

    return render_template("add_item.html", desa=DESA)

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
        desa=DESA
    )




@app.route("/item/<item_id>")
def detail_item(item_id):
    item = get_barang_by_id(item_id)

    if item is None:
        abort(404)

    return render_template("detail.html", item=item, desa=DESA)



if __name__ == "__main__":
    app.run(debug=False, port=5001)