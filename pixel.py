
"""
Gambar pixel-art yang dibuat lewat kode (tanpa file gambar).

Cara baca tabel: satu huruf = satu kotak pixel, titik (.) = kosong.
Warna tiap huruf ada di kamus (dict) palet masing-masing sprite.

Semua sprite digambar dalam satuan "pixel gambar". Ukuran di layar diatur
dari CSS lewat variabel --px / --dpx / --mpx / --cpx, selalu kelipatan bulat,
jadi ukuran pixel-nya konsisten dan proporsional di semua layar.
"""

import math
from urllib.parse import quote

INK = "#3a2410"


# =====================================================================
# ALAT DASAR
# =====================================================================

def _kotak(x, y, w, h, warna):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{warna}"/>'


def _gambar(baris, pal, x0=0, y0=0):
    """Ubah tabel huruf jadi deretan <rect> (kotak sebaris digabung)."""
    hasil = ""
    for y, teks in enumerate(baris):
        x = 0
        while x < len(teks):
            if teks[x] == ".":
                x += 1
                continue
            akhir = x
            while akhir < len(teks) and teks[akhir] == teks[x]:
                akhir += 1
            hasil += _kotak(x + x0, y + y0, akhir - x, 1, pal[teks[x]])
            x = akhir
    return hasil


def _svg(isi, lebar, tinggi, kelas="", ukuran=""):
    return (f'<svg class="{kelas}" viewBox="0 0 {lebar} {tinggi}" {ukuran} '
            f'shape-rendering="crispEdges" aria-hidden="true">{isi}</svg>')


def _sprite(baris, pal, kelas=""):
    lebar = max(len(b) for b in baris)
    baris = [b.ljust(lebar, ".") for b in baris]
    return _svg(_gambar(baris, pal), lebar, len(baris), kelas)


def _uri(isi, lebar, tinggi):
    """SVG kecil -> url(data:...) untuk background yang diulang (tile)."""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {lebar} {tinggi}" '
           f'shape-rendering="crispEdges">{isi}</svg>')
    return "url('data:image/svg+xml," + quote(svg, safe="") + "')"


# =====================================================================
# IKON BARANG (10 x 10) - dipakai sebagai placeholder kalau foto belum ada
# =====================================================================

ICON_PAL = {"k": INK, "o": "#e8742a", "y": "#f2b632", "w": "#fffaf0",
            "t": "#2f8f83", "n": "#b5793f", "d": "#5a3a24"}

IKON = {
    "sepatu": ["..........", "..kkkk....", "..kwwk....", "..kwwwk...", "..kwwwwkk.",
               ".kwwwwwwwk", ".kwwwwwwwk", ".kkkkkkkkk", ".koooooook", ".........."],
    "botol": ["......k...", "......k...", "..kkkkkkk.", "..koooook.", "..kttttk..",
              "..kttwtk..", "..kttwtk..", "..kttttk..", "...kttk...", "...kkkk..."],
    "pakaian": ["..kkkkkk..", ".knnkknnk.", "knnnkknnnk", "knnnkknnnk", "knnnnnnnnk",
                "knnnnnnnnk", "kn.knnk.nk", "kn.knnk.nk", "kk.kkkk.kk", ".........."],
    "kartu": ["..........", "kkkkkkkkkk", "kwwwwwwwwk", "kookwwwwwk", "kookwwwwwk",
              "kwwwwwwwwk", "kkkkkkwwwk", "kwwwwwwwwk", "kkkkkkkkkk", ".........."],
    "elektronik": ["..........", "...kkkk...", "..kwwwwk..", ".kwwwwwwk.", ".kkkkkkkk.",
                   ".kwwwowwk.", ".kwwwwwwk.", "..kwwwwk..", "...kkkk...", ".........."],
    "lainnya": ["..........", ".kkkkkkkk.", "kyyyyyyyyk", "kkkkkkkkkk", "kyyykkyyyk",
                "kyyykkyyyk", "kyyyyyyyyk", "kyyyyyyyyk", "kkkkkkkkkk", ".........."],
}


def icon(kategori):
    return _sprite(IKON.get(kategori, IKON["lainnya"]), ICON_PAL, "ic")


# =====================================================================
# DETEKTIF (20 x 25) - topi fedora, mantel, dasi merah, kaca pembesar
# =====================================================================

DET = {
    "k": INK, "h": "#8a5a2b", "H": "#5a3a1a", "y": "#f2b632",
    "s": "#f2c9a0", "r": "#ee9a86", "m": "#c0604a",
    "c": "#c9923f", "C": "#a56d2c", "l": "#e8be70", "R": "#d9503a",
    "p": "#3d4a6b", "P": "#6b4423",
}

# kepala + badan (16 kolom, baris 0-20)
BADAN = [
    ".....kkkkkk.....",   # 0  puncak topi
    "....khhhhhhk....",   # 1
    "....khhhhhhk....",   # 2
    "....kyyyyyyk....",   # 3  pita topi
    "..kkhhhhhhhhkk..",   # 4
    ".kHHHHHHHHHHHHk.",   # 5  pinggiran topi
    "..kkkkkkkkkkkk..",   # 6
    "...kssssssssk...",   # 7  wajah (mata digambar terpisah)
    "...kssssssssk...",   # 8
    "...kssssssssk...",   # 9
    "...ksrssssrsk...",   # 10 pipi
    "....kssmmssk....",   # 11 mulut
    ".....kkkkkk.....",   # 12 dagu
    "..kcclRRRRlcck..",   # 13 kerah + dasi
    "..kCccCRRCccCk..",   # 14
    "..kCcccCCcccCk..",   # 15
    "..kCcycCCcycCk..",   # 16 kancing
    "..kCcccCCcccCk..",   # 17
    "..kCCCCyyCCCCk..",   # 18 sabuk
    ".kcccccccccccck.",   # 19 ujung mantel
    ".kkkkkkkkkkkkkk.",   # 20
]

# kaki mulai di baris 20 (menyelip di bawah mantel supaya tidak ada celah)
KAKI_DIAM = [
    "...kppk..kppk...",
    "...kppk..kppk...",
    "...kppk..kppk...",
    "..kPPPk..kPPPk..",
    "..kkkkk..kkkkk..",
]
KAKI_A = [
    "..kppk....kppk..",
    "..kppk....kppk..",
    "..kppk....kppk..",
    ".kPPPk....kPPPk.",
    ".kkkkk....kkkkk.",
]
KAKI_B = [
    "....kppkkppk....",
    "....kppkkppk....",
    "....kppkkppk....",
    "...kPPPkkPPPk...",
    "...kkkkkkkkkk...",
]


def _lensa():
    """Kaca pembesar + tangan (digambar terpisah supaya bisa bergoyang)."""
    s = ""
    for x in (15, 16, 17):
        s += _kotak(x, 10, 1, 1, INK) + _kotak(x, 14, 1, 1, INK)
    for y in (11, 12, 13):
        s += _kotak(14, y, 1, 1, INK) + _kotak(18, y, 1, 1, INK)
    s += _kotak(15, 11, 3, 3, "#bfe8ff") + _kotak(15, 11, 1, 1, "#ffffff")
    s += _kotak(16, 15, 1, 1, INK)                                 # gagang
    s += _kotak(15, 16, 2, 2, "#f2c9a0")                           # tangan
    s += _kotak(13, 15, 2, 1, INK) + _kotak(13, 18, 2, 1, INK)     # garis lengan
    s += _kotak(13, 16, 2, 2, "#c9923f")                           # lengan
    return s


def _bintang(x, y):
    return _kotak(x + 1, y, 1, 3, "#ffd45e") + _kotak(x, y + 1, 3, 1, "#ffd45e")


def detektif(jalan=False, kelas="det"):
    """
    Detektif pixel-art.
    jalan=True  -> kaki bergantian (dipakai di jalan desa).
    jalan=False -> berdiri (maskot di atas, bisa bereaksi lewat JavaScript).
    """
    badan = _gambar(BADAN, DET)

    mata_n = _kotak(6, 8, 1, 2, INK) + _kotak(9, 8, 1, 2, INK)
    mata_s = (_kotak(5, 7, 2, 3, "#fffaf0") + _kotak(9, 7, 2, 3, "#fffaf0")
              + _kotak(6, 8, 1, 2, INK) + _kotak(9, 8, 1, 2, INK))
    mata_d = "".join(_kotak(x, y, 1, 1, INK) for x, y in
                     [(4, 7), (6, 7), (5, 8), (4, 9), (6, 9),
                      (9, 7), (11, 7), (10, 8), (9, 9), (11, 9)])
    mulut = _kotak(7, 10, 2, 2, INK)

    seru = (_kotak(16, 0, 4, 5, INK) + _kotak(17, 1, 2, 3, "#ff4d2e")
            + _kotak(16, 6, 4, 3, INK) + _kotak(17, 7, 2, 1, "#ff4d2e"))

    bintang = (f'<g class="st1">{_bintang(17, 1)}{_bintang(15, 5)}</g>'
               f'<g class="st2">{_bintang(15, 1)}{_bintang(17, 5)}</g>')

    if jalan:
        kaki = (f'<g class="f1">{_gambar(KAKI_A, DET, y0=20)}</g>'
                f'<g class="f2">{_gambar(KAKI_B, DET, y0=20)}</g>')
    else:
        kaki = f'<g>{_gambar(KAKI_DIAM, DET, y0=20)}</g>'

    isi = (
        f'{kaki}'
        f'<g class="bob">{badan}'
        f'<g class="eyes-n">{mata_n}</g>'
        f'<g class="eyes-s">{mata_s}</g>'
        f'<g class="eyes-d">{mata_d}</g>'
        f'<g class="mouth-s">{mulut}</g>'
        f'<g class="lens">{_lensa()}</g>'
        f'</g>'
        f'<g class="fx-ex">{seru}</g>'
        f'<g class="fx-star">{bintang}</g>'
    )
    return _svg(isi, 20, 25, kelas)


# =====================================================================
# BANGUNAN
# =====================================================================

def rumah(atap, atap_gelap, dinding, dinding_gelap, tenda=None):
    s = _kotak(12, 0, 2, 4, "#7a4a2a")                       # cerobong
    for r in range(5):                                        # atap
        s += _kotak(4 - r, 2 + r, 10 + 2 * r, 1, atap_gelap if r == 4 else atap)
    s += _kotak(1, 7, 16, 7, dinding) + _kotak(1, 10, 16, 1, dinding_gelap)
    if tenda:                                                 # tenda toko
        for i in range(8):
            s += _kotak(1 + 2 * i, 7, 2, 1, tenda if i % 2 == 0 else "#fff3d6")
    for x in (2, 12):                                         # dua jendela
        s += _kotak(x, 8, 4, 4, "#fff3d6") + _kotak(x + 1, 9, 2, 2, "#9edcf6")
    s += _kotak(7, 10, 4, 4, "#4a2a12") + _kotak(10, 12, 1, 1, "#f2b632")  # pintu
    return _svg(s, 18, 14)


def rektorat():
    """Miniatur pixel-art Gedung Rektorat Universitas Indonesia."""
    s = ""
    s += _kotak(4, 40, 32, 2, "#547b36")                      # bayangan
    s += _kotak(5, 37, 30, 3, "#6b4423")                      # fondasi

    # atap piramida merah (bertangga, bukan polygon, supaya pixel-nya rapi)
    for i, w in enumerate([2, 4, 6, 8, 12, 14, 16, 20]):
        x = 20 - w // 2
        s += _kotak(x, i, w, 1, "#a9362b")
        if w > 4:
            s += _kotak(x + 2, i, w - 4, 1, "#d45a43")
    s += _kotak(9, 8, 22, 2, "#743323")

    s += _kotak(12, 10, 16, 26, "#263d4b")                   # menara kaca
    for y in [12, 16, 20, 24, 28]:                            # balkon bertingkat
        s += _kotak(9, y, 22, 2, "#9e4936")
        s += _kotak(10, y, 20, 1, "#d16a4b")
        for x in [12, 16, 20, 24]:
            s += _kotak(x, y + 2, 2, 2, "#9edcf6")

    s += _kotak(8, 31, 24, 6, "#d9b987")                     # tiang bawah
    for x in [10, 16, 24, 30]:
        s += _kotak(x, 31, 1, 6, "#75472d")

    s += _kotak(1, 33, 8, 3, "#bd4936") + _kotak(31, 33, 8, 3, "#bd4936")   # sayap
    s += _kotak(2, 36, 7, 3, "#e4c99a") + _kotak(31, 36, 7, 3, "#e4c99a")
    s += _kotak(4, 36, 2, 2, "#9edcf6") + _kotak(33, 36, 2, 2, "#9edcf6")
    return _svg(s, 40, 42)


def kopdes():
    """Bangunan koperasi desa."""
    s = _kotak(2, 10, 24, 16, "#e5c99b") + _kotak(2, 24, 24, 3, "#8a5a2b")
    s += _kotak(0, 7, 28, 3, "#8f2f20") + _kotak(3, 4, 22, 3, "#b5412e") + _kotak(6, 1, 16, 3, "#d45a43")
    s += _kotak(6, 10, 16, 5, "#fff3d6") + _kotak(7, 11, 14, 3, "#f2b632")
    s += _kotak(3, 16, 5, 6, "#9edcf6") + _kotak(20, 16, 5, 6, "#9edcf6")
    s += _kotak(10, 17, 7, 9, "#6b4423") + _kotak(15, 21, 1, 1, "#f2b632")
    s += _kotak(3, 15, 22, 1, "#e84a5f")
    for x in (3, 9, 15, 21):
        s += _kotak(x, 15, 3, 2, "#fff3d6")
    return _svg(s, 28, 27)


def sppg():
    """Bangunan SPPG."""
    s = _kotak(2, 10, 30, 19, "#efd9a7") + _kotak(2, 26, 30, 3, "#8a5a2b")
    s += _kotak(0, 7, 34, 3, "#3f6fb5") + _kotak(4, 4, 26, 3, "#2f548c") + _kotak(8, 1, 18, 3, "#5b8fd1")
    s += _kotak(8, 11, 18, 5, "#fff3d6") + _kotak(9, 12, 16, 3, "#f2b632")
    s += _kotak(4, 18, 6, 5, "#9edcf6") + _kotak(24, 18, 6, 5, "#9edcf6")
    s += _kotak(13, 18, 8, 11, "#6b4423") + _kotak(19, 23, 1, 1, "#f2b632")
    s += _kotak(11, 17, 12, 1, "#d45a43")
    return _svg(s, 34, 29)


# =====================================================================
# POHON, SEMAK, BUNGA, LAMPU, PAPAN, BARANG HILANG
# =====================================================================

def pohon():
    s = ""
    for i, lebar in enumerate([2, 4, 6, 4, 6, 8, 6, 8, 10]):
        s += _kotak((10 - lebar) // 2, i, lebar, 1, "#2f7a35" if i % 2 == 0 else "#46a64c")
    return _svg(s + _kotak(4, 9, 2, 3, "#6b4423"), 10, 12)


def pinus():
    s = ""
    for y, w in enumerate([1, 3, 5, 3, 5, 7, 5, 7, 9]):
        x0 = (9 - w) // 2
        terang = (w + 1) // 2
        s += _kotak(x0, y, terang, 1, "#46a64c")
        if w - terang > 0:
            s += _kotak(x0 + terang, y, w - terang, 1, "#2a6e33")
    s += _kotak(3, 9, 3, 3, "#6b4423")
    return _svg(s, 9, 12)


BUSH_PAL = {"k": "#245a2a", "a": "#2f7a35", "A": "#56b85a"}
BUSH = [
    "..kkkk..",
    ".kAAaak.",
    "kAAAaaak",
    "kAaaaaak",
    ".kkkkkk.",
]


def semak():
    return _sprite(BUSH, BUSH_PAL)


def bunga(warna):
    return _sprite([".c.", "cyc", ".c.", ".s.", ".s."],
                   {"c": warna, "y": "#f2b632", "s": "#3d8f3d"})


LAMPU_PAL = {"k": INK, "y": "#ffe08a", "w": "#fffaf0", "h": "#6b4423"}
LAMPU = [
    ".kkkkkk.",
    "kkyyyykk",
    "kywwwwyk",
    "kyyyyyyk",
    ".kkkkkk.",
    "..khhk..",
    "..khhk..",
    "..khhk..",
    "..khhk..",
    "..khhk..",
    "..khhk..",
    "..khhk..",
    ".kkhhkk.",
    ".kkkkkk.",
]


def lampu():
    return _sprite(LAMPU, LAMPU_PAL)


PAPAN_PAL = {"k": INK, "h": "#c9923f", "w": "#fffaf0", "y": "#f2b632", "r": "#d9503a"}
PAPAN = [
    "kkkkkkkkkkkkkk",
    "khhhhhhhhhhhhk",
    "khwwwhyyyhrrhk",
    "khwkwhykyhrrhk",
    "khwwwhyyyhhhhk",
    "khhhhhhhhhhhhk",
    "kkkkkkkkkkkkkk",
    "...kh....hk...",
    "...kh....hk...",
    "...kh....hk...",
]


def papan():
    return _sprite(PAPAN, PAPAN_PAL)


def dompet():
    return _sprite([".kkkkk.", "kbbbbbk", "kbbybbk", "kbbbbbk", ".kkkkk."],
                   {"k": INK, "b": "#8a5a2b", "y": "#f2b632"})


def kunci():
    return _sprite(["yyy....", "y.yyyyy", "yyy.y.y"], {"y": "#f2b632"})


def hp():
    return _sprite(["kkkkkkk", "kbbbbbk", "kbbbbbk", "kkkkkkk"],
                   {"k": INK, "b": "#9edcf6"})


def kilau():
    """Bintang kecil yang berkedip di atas barang hilang."""
    return _sprite(["..w..", "..w..", "wwyww", "..w..", "..w.."],
                   {"w": "#ffffff", "y": "#ffe08a"}, "spark")


def kupu(warna):
    buka = _sprite(["cc.cc", "cckcc", ".c.c."], {"c": warna, "k": INK}, "k1")
    tutup = _sprite(["..c..", ".ckc.", "..c.."], {"c": warna, "k": INK}, "k2")
    return buka + tutup


# =====================================================================
# LANGIT: awan (ukuran pixel SAMA semua), burung, matahari
# =====================================================================

AWAN = [
    [
        "........xxxxxxx",
        "......xxxxxxxxxxx.xxxx",
        "....xxxxxxxxxxxxxxxxxxxx",
        "..xxxxxxxxxxxxxxxxxxxxxxx",
        "xxxxxxxxxxxxxxxxxxxxxxxxxx",
        ".xxxxxxxxxxxxxxxxxxxxxxxx",
    ],
    [
        "......xxxxx",
        "....xxxxxxxxx.xxx",
        "..xxxxxxxxxxxxxxxxx",
        "xxxxxxxxxxxxxxxxxxxx",
        ".xxxxxxxxxxxxxxxxxx",
    ],
    [
        ".........xxxxxx",
        "..xxxx..xxxxxxxxx",
        ".xxxxxxxxxxxxxxxxxx",
        "xxxxxxxxxxxxxxxxxxxxxx",
        "xxxxxxxxxxxxxxxxxxxxxxxx",
        ".xxxxxxxxxxxxxxxxxxxxx",
    ],
]


def awan_lebar(i):
    return max(len(b) for b in AWAN[i % len(AWAN)])


def awan(i):
    baris = AWAN[i % len(AWAN)]
    lebar = awan_lebar(i)
    s = ""
    for y, teks in enumerate(baris):
        warna = "#cfe6f5" if y == len(baris) - 1 else "#ffffff"
        s += _gambar([teks.ljust(lebar, ".")], {"x": warna}, y0=y)
    return _svg(s, lebar, len(baris))


BURUNG_A = ["k.....k", "kk...kk", ".kk.kk.", "..kkk.."]
BURUNG_B = ["..kkk..", ".kkkkk.", "kk...kk", "k.....k"]


def burung():
    pal = {"k": INK}
    isi = (f'<g class="b1">{_gambar(BURUNG_A, pal)}</g>'
           f'<g class="b2">{_gambar(BURUNG_B, pal)}</g>')
    return _svg(isi, 7, 4)


def matahari():
    s = ""
    inti = ["..xxxx..", ".xxxxxx.", "xxxxxxxx", "xxxxxxxx",
            "xxxxxxxx", "xxxxxxxx", ".xxxxxx.", "..xxxx.."]
    for y, teks in enumerate(inti):
        s += _gambar([teks], {"x": "#ffe9a0" if y == 0 else "#ffd45e"}, x0=2, y0=y + 2)
    sinar1 = "".join(_kotak(x, y, w, h, "#ffe08a") for x, y, w, h in
                     [(5, 0, 2, 1), (5, 11, 2, 1), (0, 5, 1, 2), (11, 5, 1, 2)])
    sinar2 = "".join(_kotak(x, y, 1, 1, "#ffe08a") for x, y in
                     [(1, 1), (10, 1), (1, 10), (10, 10)])
    return _svg(f'{s}<g class="r1">{sinar1}</g><g class="r2">{sinar2}</g>', 12, 12)


# =====================================================================
# TILE (background yang diulang): bukit, rumput, jalan, pagar
# =====================================================================

def _tile_bukit(lebar, tinggi, dasar, a1, a2, fase, warna, warna_atas):
    kolom = []
    for x in range(lebar):
        t = 2 * math.pi * x / lebar
        h = dasar + a1 * math.sin(t + fase) + a2 * math.sin(2 * t + 2 * fase)
        kolom.append(max(2, min(tinggi, round(h))))
    s = ""
    x = 0
    while x < lebar:
        akhir = x
        while akhir < lebar and kolom[akhir] == kolom[x]:
            akhir += 1
        atas = tinggi - kolom[x]
        s += _kotak(x, atas, akhir - x, kolom[x], warna)
        s += _kotak(x, atas, akhir - x, 1, warna_atas)
        x = akhir
    return _uri(s, lebar, tinggi)


def _tile_rumput():
    s = _kotak(0, 0, 16, 16, "#78c158")
    for x, y in [(2, 3), (10, 1), (6, 9), (13, 12), (1, 13)]:
        s += _kotak(x + 1, y, 1, 1, "#5aa245") + _kotak(x, y + 1, 1, 1, "#5aa245") \
            + _kotak(x + 2, y + 1, 1, 1, "#5aa245")
    for x, y in [(7, 4), (14, 6), (4, 7), (11, 10), (8, 14), (15, 2)]:
        s += _kotak(x, y, 1, 1, "#92d86f")
    return _uri(s, 16, 16)


def _tile_jalan():
    s = _kotak(0, 0, 16, 12, "#d2a86f")
    s += _kotak(0, 0, 16, 1, "#a97c49") + _kotak(0, 1, 16, 1, "#e6c796")
    s += _kotak(0, 11, 16, 1, "#a97c49") + _kotak(0, 10, 16, 1, "#bf9459")
    for x, y, w in [(2, 4, 2), (9, 7, 1), (12, 3, 1), (5, 8, 1), (14, 8, 2)]:
        s += _kotak(x, y, w, 1, "#b58a54")
    for x, y in [(7, 3), (1, 7), (11, 5), (4, 5)]:
        s += _kotak(x, y, 1, 1, "#e6c796")
    return _uri(s, 16, 12)


PAGAR_PAL = {"k": INK, "w": "#fff3d6", "h": "#a56d2c"}
PAGAR = [
    "...kk...",
    "..kwwk..",
    "..kwwk..",
    "hhkwwkhh",
    "..kwwk..",
    "..kwwk..",
    "hhkwwkhh",
    "..kwwk..",
    "..kwwk..",
    "..kkkk..",
]


def _tile_pagar():
    return _uri(_gambar(PAGAR, PAGAR_PAL), 8, 10)


# =====================================================================
# DESA (langit bergerak + pemandangan di bagian bawah halaman)
# =====================================================================

def _pos(isi, kiri, bawah, lebar, kelas="", dalam=""):
    """Letakkan sprite. 'bawah' dan 'lebar' dalam satuan pixel gambar (u)."""
    z = 80 - int(bawah)
    return (f'<span class="s {kelas}" style="left:{kiri}%;bottom:calc(var(--px)*{bawah});'
            f'width:calc(var(--px)*{lebar});z-index:{z}">{dalam}{isi}</span>')


def _label(penuh, pendek=None):
    if pendek:
        return (f'<span class="lbl"><span class="full">{penuh}</span>'
                f'<span class="short">{pendek}</span></span>')
    return f'<span class="lbl">{penuh}</span>'


def desa():
    # ----- langit (fixed di belakang isi halaman) -----
    awan_html = "".join(
        f'<span class="cloud" style="--y:{y}%;--w:{awan_lebar(i)};--d:{dur}s;--t:-{tunda}s">{awan(i)}</span>'
        for i, (y, dur, tunda) in enumerate([(13, 120, 15), (31, 150, 90), (7, 180, 140), (46, 135, 50)])
    )
    burung_html = "".join(
        f'<span class="bird" style="--y:{y}%;--d:{dur}s;--t:-{tunda}s">{burung()}</span>'
        for y, dur, tunda in [(21, 60, 20), (38, 80, 55)]
    )

    # ----- bangunan & pohon -----
    objek = "".join([
        _pos(rektorat(), 1, 14, 40, "", _label("UNIVERSITAS INDONESIA", "UI")),
        _pos(kopdes(), 24, 14, 28, "", _label("KOPDES")),
        _pos(sppg(), 43, 14, 34, "", _label("SPPG")),
        _pos(rumah("#2f7a35", "#235c28", "#d9b27c", "#b88f56", "#e84a5f"), 67, 15, 18),
        _pos(pohon(), 36.5, 21, 10),
        _pos(pinus(), 90, 17, 9),
        _pos(pohon(), 83, 22, 10, "wide"),
        _pos(pinus(), 60.5, 24, 9, "wide"),
        _pos(papan(), 58, 13, 14, "wide"),
        _pos(lampu(), 21, 13, 8),
        _pos(lampu(), 78, 13, 8, "wide"),
    ])

    # ----- pagar -----
    pagar_url = _tile_pagar()
    pagar = "".join(
        f'<span class="fence {kelas}" style="left:{kiri}%;bottom:calc(var(--px)*13);'
        f'width:calc(var(--px)*{8 * n});z-index:{80 - 13};background-image:{pagar_url}"></span>'
        for kiri, n, kelas in [(35, 3, ""), (74, 3, "wide")]
    )

    # ----- semak & bunga -----
    semak_html = "".join(
        _pos(semak(), x, b, 8, k)
        for x, b, k in [(10, 15, ""), (34, 13, ""), (56, 14, "wide"), (81, 13, ""), (96, 14, "")]
    )
    bunga_html = "".join(
        f'<span class="s fl {k}" style="left:{x}%;bottom:calc(var(--px)*{b});'
        f'width:calc(var(--px)*3);z-index:{80 - b};--d:-{i * 0.4}s">{bunga(c)}</span>'
        for i, (x, b, c, k) in enumerate([
            (6, 14, "#fffaf0", ""), (18, 13, "#e84a5f", ""), (27, 15, "#f2b632", "wide"),
            (40, 13, "#fffaf0", ""), (49, 15, "#e84a5f", "wide"), (65, 13, "#f2b632", ""),
            (75, 15, "#fffaf0", "wide"), (86, 13, "#e84a5f", ""), (93, 15, "#f2b632", "wide"),
        ])
    )

    # ----- barang hilang berkilau di rumput (tema Lost & Found) -----
    barang = "".join([
        _pos(kunci(), 19.5, 12.5, 7, "item", kilau()),
        _pos(dompet(), 54, 12.5, 7, "item", kilau()),
        _pos(hp(), 85, 12.5, 7, "item wide", kilau()),
    ])

    kupu_html = "".join(
        f'<span class="s kupu {k}" style="left:{x}%;bottom:calc(var(--px)*{b});width:calc(var(--px)*5);'
        f'z-index:90;--d:-{d}s">{kupu(c)}</span>'
        for x, b, c, k, d in [(30, 24, "#ff9ec7", "", 0), (70, 28, "#ffd45e", "wide", 5)]
    )

    return f'''
<div class="sky-layer" aria-hidden="true">{awan_html}{burung_html}</div>

<div class="village" aria-hidden="true">

    <span class="sun" style="width:calc(var(--px)*12)">{matahari()}</span>

    <div class="hills far" style="background-image:{_tile_bukit(120, 22, 14, 5, 2, 0.5, "#9dd49a", "#b4e2ac")}"></div>
    <div class="hills near" style="background-image:{_tile_bukit(96, 16, 9, 4, 2, 2.0, "#7fc77a", "#97d690")}"></div>

    <div class="grass" style="background-image:{_tile_rumput()}"></div>

    {objek}
    {pagar}
    {semak_html}
    {bunga_html}
    {barang}
    {kupu_html}

    <div class="road" style="background-image:{_tile_jalan()}"></div>

    <div class="walker">
        <span class="speech">where's my stuff? T_T</span>
        <div class="flip">{detektif(True, "det walk")}</div>
    </div>

</div>
'''


HERO = detektif(False, "det")
DESA = desa()
# =====================================================================
# AVATAR (tombol login di pojok kanan atas) - kepala detektif saja
# =====================================================================

def avatar():
    """Wajah detektif kecil (topi + muka) untuk tombol login dan kotak notifikasi."""
    isi = _gambar(BADAN[:13], DET) + _kotak(6, 8, 1, 2, INK) + _kotak(9, 8, 1, 2, INK)
    return _svg(isi, 16, 13, "avatar")


AVATAR = avatar()