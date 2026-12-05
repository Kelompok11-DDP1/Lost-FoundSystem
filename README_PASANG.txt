PERBAIKAN 404 HALAMAN DETAIL BARANG

File yang perlu diganti/ditambahkan:
1. app.py (replace)
2. config.py (replace)
3. templates/detail.html (replace)
4. static/css/detail.css (file baru)

Yang diperbaiki:
- Menambahkan route /item/<item_id> di Flask.
- Mengambil satu data dari tabel Supabase "items" berdasarkan kolom id.
- Menampilkan foto, nama barang, jenis laporan, status, deskripsi, lokasi, kategori (jika ada), dan tombol WhatsApp (jika kontak tersedia).
- Jika ID tidak ditemukan, halaman menampilkan 404.

Cara memasang:
1. Backup project.
2. Extract ZIP ini ke folder project.
3. Replace app.py dan config.py.
4. Letakkan detail.html di folder templates.
5. Letakkan detail.css di static/css.
6. Jalankan kembali aplikasi dengan python app.py.

Catatan:
- Perbaikan ini mengasumsikan tabel "items" memiliki kolom "id" yang dipakai oleh link kartu barang.
- Kode Supabase yang ada di project tidak diubah selain menambahkan fungsi untuk mengambil barang berdasarkan ID.
- File Items, list.css, pixel.py, dan animasi pixel tidak diubah.
- Aku sudah memeriksa sintaks Python dan template Jinja, tetapi belum bisa menguji query ke Supabase milikmu dari sini.
