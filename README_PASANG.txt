FILE YANG DIPERBARUI
- app.py
- config.py
- templates/index.html
- templates/add_item.html
- static/css/pages.css

TIDAK DIUBAH:
- templates/list.html
- static/css/list.css
- pixel.py
- list_page.py
- static/css/style.css

Cara pasang:
1. Backup project terlebih dahulu.
2. Extract ZIP ini.
3. Copy file sesuai folder dan replace file lama.
4. Jalankan python app.py.
5. Buka http://127.0.0.1:5001 lalu hard refresh Ctrl+Shift+R.

Catatan:
Pencarian sekarang mencocokkan nama_barang, deskripsi, dan kategori.
Saat upload, nilai kategori ikut disimpan ke kolom kategori tabel items di Supabase.
Pastikan tabel items memiliki kolom kategori (sesuai field kategori yang sudah ada di form dan digunakan list_page.py).
