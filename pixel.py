"""
Gambar pixel yang dibuat lewat kode (tanpa file gambar).
Setiap huruf di tabel = satu kotak pixel; titik (.) = kosong.
"""

INK = "#3a2410"
WARNA = {
    "k": INK, "o": "#e8742a", "y": "#f2b632", "w": "#fffaf0", "t": "#2f8f83",
    "n": "#b5793f", "d": "#5a3a24",                       # ikon barang
    "h": "#8a5a2b", "H": "#5a3a1a", "s": "#f2c9a0", "e": INK,
    "c": "#c9923f", "C": "#a56d2c", "l": INK, "g": INK, "b": "#bfe8ff",  # detektif
}


def _kotak(x, y, w, h, warna):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{warna}"/>'


def _gambar(baris, y0=0):
    """Ubah tabel huruf menjadi deretan <rect> (kotak yang sebaris digabung)."""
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
            hasil += _kotak(x, y + y0, akhir - x, 1, WARNA[teks[x]])
            x = akhir
    return hasil


def _svg(isi, lebar, tinggi, kelas="", ukuran=""):
    return (f'<svg class="{kelas}" viewBox="0 0 {lebar} {tinggi}" {ukuran} '
            f'shape-rendering="crispEdges" aria-hidden="true">{isi}</svg>')


# ---------------- ikon barang (10 x 10) ----------------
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
    return _svg(_gambar(IKON.get(kategori, IKON["lainnya"])), 10, 10, "ic")



# ---------------- detektif (16 x 20) ----------------

BADAN = [
    "....HHHHHHHH....",
    "....hhhhhhhh....",
    "..HHHHHHHHHHHH..",
    "...ssssssssss...",
    "...ssseesssss...",
    "...ssssssssss...",
    "....ssssssss....",
    ".....CCllCC.....",
    "...lccccccccl...",
    "..lccccccccccl..",
    ".lccccccccccccl.",
    ".lccccccccccccl.",
    "..lccccccccccl..",
    "...lccccccccl...",
    "....lcccccl.....",
    ".....llll.......",
]

KAKI_LEBAR = [
    "..lll....lll....",
    "..lll....lll....",
    ".llll....llll...",
    ".llll....llll...",
]

KAKI_RAPAT = [
    "....lll..lll....",
    "....lll..lll....",
    "...llll..llll...",
    "...llll..llll...",
]


def detektif(jalan, lebar, tinggi):
    """Detektif pixel-art dengan kaca pembesar."""

    badan = _gambar(BADAN)

    kaca_pembesar = (
        _kotak(10, 11, 2, 1, "#f2c9a0")
        + _kotak(12, 10, 4, 1, INK)
        + _kotak(11, 11, 1, 2, INK)
        + _kotak(15, 11, 1, 2, INK)
        + _kotak(12, 11, 3, 2, "#bfe8ff")
        + _kotak(12, 13, 4, 1, INK)
        + _kotak(14, 14, 1, 2, INK)
    )

    if jalan:
        kaki = (
            f'<g class="f1">{_gambar(KAKI_LEBAR, 16)}</g>'
            f'<g class="f2">{_gambar(KAKI_RAPAT, 16)}</g>'
        )
    else:
        kaki = f'<g>{_gambar(KAKI_RAPAT, 16)}</g>'

    isi = (
        f'<g class="{"bobb" if jalan else ""}">'
        f'{badan}{kaca_pembesar}'
        f'</g>{kaki}'
    )

    return _svg(
        isi,
        16,
        20,
        "",
        f'width="{lebar}" height="{tinggi}"'
    )



# ---------------- rumah, pohon, awan, matahari ----------------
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


def pohon():
    s = ""
    for i, lebar in enumerate([2, 4, 6, 4, 6, 8, 6, 8, 10]):
        s += _kotak((10 - lebar) // 2, i, lebar, 1, "#2f7a35" if i % 2 == 0 else "#46a64c")
    return _svg(s + _kotak(4, 9, 2, 3, "#6b4423"), 10, 12)


def _bentuk(baris, warna_fn):
    s = ""
    for y, teks in enumerate(baris):
        x = 0
        while x < len(teks):
            if teks[x] != "x":
                x += 1
                continue
            akhir = x
            while akhir < len(teks) and teks[akhir] == "x":
                akhir += 1
            s += _kotak(x, y, akhir - x, 1, warna_fn(y))
            x = akhir
    return s


def awan():
    baris = ["....xxxx........", "..xxxxxxxx.xx...", ".xxxxxxxxxxxxxx.",
             "xxxxxxxxxxxxxxxx", "..xxxxxxxxxxxx.."]
    return _svg(_bentuk(baris, lambda y: "#ffffff" if y < 4 else "#d3ecfa"), 16, 5)


def matahari():
    baris = ["..xxxx..", ".xxxxxx.", "xxxxxxxx", "xxxxxxxx", "xxxxxxxx", "xxxxxxxx", ".xxxxxx.", "..xxxx.."]
    return _svg(_bentuk(baris, lambda y: "#ffe9a0" if y == 0 else "#ffd45e"), 8, 8)


def rektorat():
    """Miniatur pixel art Gedung Rektorat Universitas Indonesia."""
    s = ""

    # Bayangan dan fondasi
    s += _kotak(4, 40, 32, 2, "#547b36")
    s += _kotak(5, 37, 30, 3, "#6b4423")

    # Atap utama berbentuk piramida merah
    s += '<polygon points="20,0 31,8 9,8" fill="#a9362b"/>'
    s += '<polygon points="20,2 28,8 12,8" fill="#d45a43"/>'
    s += _kotak(9, 8, 22, 2, "#743323")

    # Menara utama dengan jendela kaca
    s += _kotak(12, 10, 16, 26, "#263d4b")

    # Balkon dan lantai bertingkat
    for y in [12, 16, 20, 24, 28]:
        s += _kotak(9, y, 22, 2, "#9e4936")
        s += _kotak(10, y, 20, 1, "#d16a4b")

        for x in [12, 16, 20, 24]:
            s += _kotak(x, y + 2, 2, 2, "#9edcf6")

    # Tiang dan bagian bawah gedung
    s += _kotak(8, 31, 24, 6, "#d9b987")
    for x in [10, 16, 24, 30]:
        s += _kotak(x, 31, 1, 6, "#75472d")

    # Sayap bangunan kiri dan kanan
    s += _kotak(1, 33, 8, 3, "#bd4936")
    s += _kotak(31, 33, 8, 3, "#bd4936")
    s += _kotak(2, 36, 7, 3, "#e4c99a")
    s += _kotak(31, 36, 7, 3, "#e4c99a")

    # Jendela sayap
    s += _kotak(4, 36, 2, 2, "#9edcf6")
    s += _kotak(33, 36, 2, 2, "#9edcf6")

    return _svg(s, 40, 42, "rektorat-pixel")


def kopdes():
    """Bangunan koperasi desa pixel-art."""
    s = ""

    # Dinding dan fondasi
    s += _kotak(2, 10, 24, 16, "#e5c99b")
    s += _kotak(2, 24, 24, 3, "#8a5a2b")

    # Atap
    s += _kotak(0, 7, 28, 3, "#8f2f20")
    s += _kotak(3, 4, 22, 3, "#b5412e")
    s += _kotak(6, 1, 16, 3, "#d45a43")

    # Papan nama KOPDES
    s += _kotak(6, 10, 16, 5, "#fff3d6")
    s += _kotak(7, 11, 14, 3, "#f2b632")

    # Jendela
    s += _kotak(3, 16, 5, 6, "#9edcf6")
    s += _kotak(20, 16, 5, 6, "#9edcf6")

    # Pintu
    s += _kotak(10, 17, 7, 9, "#6b4423")
    s += _kotak(15, 21, 1, 1, "#f2b632")

    # Kanopi
    s += _kotak(3, 15, 22, 1, "#e84a5f")
    s += _kotak(3, 15, 3, 2, "#fff3d6")
    s += _kotak(9, 15, 3, 2, "#fff3d6")
    s += _kotak(15, 15, 3, 2, "#fff3d6")
    s += _kotak(21, 15, 3, 2, "#fff3d6")

    return _svg(s, 28, 27)


def sppg():
    """Bangunan SPPG pixel-art."""
    s = ""

    # Fondasi dan dinding
    s += _kotak(2, 10, 30, 19, "#efd9a7")
    s += _kotak(2, 26, 30, 3, "#8a5a2b")

    # Atap
    s += _kotak(0, 7, 34, 3, "#3f6fb5")
    s += _kotak(4, 4, 26, 3, "#2f548c")
    s += _kotak(8, 1, 18, 3, "#5b8fd1")

    # Papan nama
    s += _kotak(8, 11, 18, 5, "#fff3d6")
    s += _kotak(9, 12, 16, 3, "#f2b632")

    # Jendela
    s += _kotak(4, 18, 6, 5, "#9edcf6")
    s += _kotak(24, 18, 6, 5, "#9edcf6")

    # Pintu
    s += _kotak(13, 18, 8, 11, "#6b4423")
    s += _kotak(19, 23, 1, 1, "#f2b632")

    # Detail dapur / makanan
    s += _kotak(11, 17, 12, 1, "#d45a43")

    return _svg(s, 34, 29)

def desa():
    """Pemandangan desa pixel UI di bagian bawah halaman."""

    awan_html = "".join(
        f'<span class="cl" style="top:{t}px;width:{w}px;animation-duration:{d}s;animation-delay:-{dl}s">{awan()}</span>'
        for t, w, d, dl in [
            (8, 80, 70, 10),
            (40, 52, 55, 40),
            (22, 100, 95, 70),
            (56, 64, 80, 25),
            (4, 44, 60, 52)
        ]
    )

    bunga = "".join(
        f'<i class="fl" style="left:{x}%;bottom:8px;background:{c}"></i>'
        for x, c in [
            (12, "#fffaf0"),
            (24, "#e84a5f"),
            (35, "#f2b632"),
            (51, "#fffaf0"),
            (64, "#e84a5f"),
            (78, "#f2b632"),
            (91, "#fffaf0")
        ]
    )

    semak = "".join(
        f'<i class="bush" style="left:{x}%"></i>'
        for x in [15, 32, 58, 76, 94]
    )

    return f'''
<div class="village" aria-hidden="true">

    <div class="sky">
        <span class="sun">{matahari()}</span>
        {awan_html}
    </div>

    <div class="grass"></div>

    <!-- Bangunan dan pepohonan -->
    <div class="scene">

        <!-- Rektorat UI di pojok kiri -->
        <span class="rektorat">
            <span class="ui-label">UNIVERSITAS INDONESIA</span>
            {rektorat()}
        </span>

        
        <!-- Rektorat UI -->
        <span class="rektorat">
            <span class="ui-label">UNIVERSITAS INDONESIA</span>
            {rektorat()}
        </span>

        <!-- Kopdes -->
        <span class="building kopdes" style="left:23%;width:95px">
            <span class="building-label">KOPDES</span>
            {kopdes()}
        </span>

        <!-- Pohon -->
        <span class="tr" style="left:40%">
            {pohon()}
        </span>

        <!-- SPPG -->
        <span class="building sppg" style="left:51%;width:110px">
            <span class="building-label">SPPG</span>
            {sppg()}
        </span>

        <!-- Rumah desa -->
        <span class="ho" style="left:76%;width:88px">
            {rumah("#2f7a35", "#235c28", "#d9b27c", "#b88f56", "#e84a5f")}
        </span>

        <span class="tr" style="left:91%">
            {pohon()}
        </span>

        {semak}
        {bunga}


        <!-- Dekorasi rumput -->
        {semak}
        {bunga}

    </div>

    <!-- Jalan -->
    <div class="road"></div>

    <!-- Detektif berjalan membawa bubble -->
    <div class="scene">
        <div class="walker">
            <div class="speech">where's my stuff? T_T</div>
            <div class="flip">{detektif(True, 48, 60)}</div>
        </div>
    </div>

</div>
'''


HERO = detektif(False, 50, 63)
DESA = desa()

