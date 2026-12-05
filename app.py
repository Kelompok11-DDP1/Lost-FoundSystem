
import re

from flask import Flask, render_template, request, redirect, url_for

from config import get_barang, tambah_barang
from list_page import bp as list_bp


app = Flask(__name__)
app.register_blueprint(list_bp)


def buat_link_wa(nomor):
    digit = re.sub(r"\D", "", nomor)

    if digit.startswith("0"):
        digit = "62" + digit[1:]
    elif digit.startswith("8"):
        digit = "62" + digit

    return f"https://wa.me/{digit}"


@app.route("/")
def index():
    return render_template("index.html", barang=get_barang())


@app.route("/add", methods=["GET", "POST"])
def add_item():
    if request.method == "POST":
        data = {
            "jenis_laporan": request.form["jenis_laporan"],
            "nama_barang": request.form["nama_barang"],
            "lokasi": request.form["lokasi"],
            "deskripsi": request.form["deskripsi"],
            "kontak": buat_link_wa(request.form["kontak"]),
            "status": False,
        }

        tambah_barang(data, request.files.get("foto"))

        return redirect(url_for("index"))

    return render_template("add_item.html")


if __name__ == "__main__":
    app.run(debug=True, port=5001)