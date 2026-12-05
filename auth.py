"""
Login, daftar, dan logout (username + password saja, tanpa verifikasi email).
Password disimpan dalam bentuk hash, jadi tidak bisa dibaca walau tabelnya bocor.
"""

import re
from functools import wraps

from flask import (
    Blueprint, render_template, request, redirect, url_for, session, flash
)
from werkzeug.security import generate_password_hash, check_password_hash

from db import cari_user, buat_user

bp = Blueprint("auth", __name__)

POLA_USERNAME = re.compile(r"^[a-z0-9_]{3,20}$")


def user_sekarang():
    """Data user yang sedang login, atau None kalau belum login."""
    if "user_id" in session:
        return {"id": session["user_id"], "username": session.get("username", "")}
    return None


def login_required(view):
    """Pasang di atas route yang hanya boleh dibuka setelah login."""

    @wraps(view)
    def bungkus(*args, **kwargs):
        if not user_sekarang():
            flash("Login dulu ya, biar bisa lanjut.", "info")
            tujuan = request.full_path.rstrip("?")
            return redirect(url_for("auth.login", next=tujuan))
        return view(*args, **kwargs)

    return bungkus


def _tujuan_aman(tujuan):
    """Hanya izinkan pindah ke halaman di web ini (cegah open redirect)."""
    if (
        tujuan
        and tujuan.startswith("/")
        and not tujuan.startswith("//")
        and "\\" not in tujuan
    ):
        return tujuan
    return url_for("index")


def _masukkan(user):
    session.clear()
    session.permanent = True
    session["user_id"] = user["id"]
    session["username"] = user["username"]


@bp.route("/login", methods=["GET", "POST"])
def login():
    tujuan = _tujuan_aman(request.values.get("next"))

    if user_sekarang():
        return redirect(tujuan)

    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")

        user = cari_user(username)

        if user and check_password_hash(user["pass"], password):
            _masukkan(user)
            return redirect(tujuan)

        flash("Username atau password salah.", "error")

    return render_template("login.html", mode="login", tujuan=tujuan)


@bp.route("/daftar", methods=["GET", "POST"])
def daftar():
    tujuan = _tujuan_aman(request.values.get("next"))

    if user_sekarang():
        return redirect(tujuan)

    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")
        ulang = request.form.get("ulang", "")

        if not POLA_USERNAME.match(username):
            flash("Username 3-20 karakter: huruf kecil, angka, atau _ saja.", "error")
        elif len(password) < 6:
            flash("Password minimal 6 karakter.", "error")
        elif password != ulang:
            flash("Password dan ulangi password belum sama.", "error")
        elif cari_user(username):
            flash("Username itu sudah dipakai, coba yang lain.", "error")
        else:
            try:
                user = buat_user(username, generate_password_hash(password))
            except Exception as e:
                print("ERROR SAAT DAFTAR:", repr(e))
                flash("Gagal mendaftar, coba lagi sebentar lagi.", "error")
            else:
                _masukkan(user)
                return redirect(tujuan)

    return render_template("login.html", mode="daftar", tujuan=tujuan)


@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("index"))