from graphviz import Digraph
from html import escape


def class_box(name, attributes=()):
    rows = "".join(
        f'<TR><TD ALIGN="LEFT">{escape(item)}</TD></TR>'
        for item in attributes
    )
    return (
        '<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" '
        'CELLPADDING="6">'
        f'<TR><TD BGCOLOR="#EAF2F8"><B>{escape(name)}</B></TD></TR>'
        f'{rows}</TABLE>>'
    )


uml = Digraph("Symboli_Rudolf", format="png")
uml.attr(rankdir="LR", splines="ortho", nodesep="0.45", ranksep="0.8")
uml.attr("node", shape="plain", fontname="Arial")
uml.attr("edge", fontname="Arial", fontsize="10", color="#52616B")

# Kuda dan silsilah
uml.node("Rudolf", label=class_box("Symboli Rudolf", [
    "Lahir: 13 Maret 1981",
    "Wafat: 4 Oktober 2011",
    "Jenis: Thoroughbred stallion",
    "Rekor: 16 balapan, 13 menang",
    "Pendapatan: ¥684.824.200",
]))
uml.node("Partholon", label=class_box("Partholon"))
uml.node("Milesian", label=class_box("Milesian"))
uml.node("SweetLuna", label=class_box("Sweet Luna"))
uml.node("SpeedSymboli", label=class_box("Speed Symboli"))

uml.edge("Rudolf", "Partholon", label="ayah")
uml.edge("Rudolf", "SweetLuna", label="ibu")
uml.edge("Partholon", "Milesian", label="ayah")
uml.edge("SweetLuna", "SpeedSymboli", label="ayah")

# Orang dan pemilik
uml.node("Farm", label=class_box("Symboli Bokujo", ["Breeder dan pemilik"]))
uml.node("Trainer", label=class_box("Pelatih", ["Yuji Nohira"]))
uml.node("Jockey", label=class_box("Joki", ["Yukio Okabe"]))

uml.edge("Rudolf", "Farm", label="breeder / pemilik")
uml.edge("Trainer", "Rudolf", label="melatih")
uml.edge("Jockey", "Rudolf", label="menunggangi")

# Karier dan prestasi
uml.node("Career", label=class_box("Karier Balap", [
    "Periode: 1983–1986",
    "Kemenangan utama: Japanese Triple Crown",
    "Menang Arima Kinen: 1984 dan 1985",
    "Menang Japan Cup dan Tenno Sho (Spring)",
]))
uml.node("Awards", label=class_box("Penghargaan", [
    "Japanese Triple Crown: 1984",
    "Horse of the Year: 1984, 1985",
    "JRA Hall of Fame: 1987",
]))

uml.edge("Rudolf", "Career", label="memiliki")
uml.edge("Rudolf", "Awards", label="meraih")

# Keturunan
for name in ("Tokai Teio", "Ayrton Symboli", "Tsurumaru Tsuyoshi"):
    node_id = name.replace(" ", "")
    uml.node(node_id, label=class_box(name))
    uml.edge("Rudolf", node_id, label="ayah")

uml.render("symboli_rudolf_uml", cleanup=True)
print("Diagram tersimpan sebagai symboli_rudolf_uml.png")