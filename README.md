# LNF System: Lost & Found

Website untuk melaporkan dan mencari barang hilang atau ditemukan di
lingkungan kampus. Tampilannya bertema pixel art ala Stardew Valley, lengkap
dengan detektif maskot dan desa pixel di bagian bawah halaman.

## Fitur

- Lapor barang hilang atau ditemukan (nama, kategori, lokasi, deskripsi, foto, kontak WhatsApp)
- Pencarian berdasarkan nama, deskripsi, dan kategori, serta filter hilang/ditemukan
- Daftar dan login dengan username dan password (tanpa verifikasi email)
- Halaman detail barang beserta kontak WhatsApp hanya bisa dibuka setelah login
- Pengguna yang belum login mendapat kotak notifikasi untuk masuk dulu
- Pemilik laporan dapat menandai barangnya sudah kembali ke pemiliknya
- Data dan foto disimpan di Supabase

## Teknologi

- Python 3 dan Flask (Jinja2)
- Supabase (database PostgreSQL dan storage foto)
- HTML, CSS, dan JavaScript (tanpa framework tambahan)

## File yang Tidak Diikutsertakan

File seperti `.env`, `.venv/`, `__pycache__/`,
dan file lokal lainnya tidak disertakan dalam repository
melalui `.gitignore`.

## Dependensi

Dependensi aplikasi tercantum dalam `requirements.txt`,
antara lain:

- Flask
- Supabase 
- python-dotenv

## Instalasi

1. Clone repository
   ```bash
   git clone <https://github.com/Kelompok11-DDP1/Lost-FoundSystem>
   cd Lost-FoundSystem
   ```
2. Buat dan aktifkan virtual environment
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   ```
3. Pasang dependensi
   ```bash
   pip install -r requirements.txt
   ```

## Konfigurasi

Salin `.env.example` menjadi `.env`, lalu isi nilainya:

|         Variabel           |                    Keterangan                       |
|----------------------------|-----------------------------------------------------|
| `SUPABASE_URL`             | URL project Supabase                                |
| `SUPABASE_PUBLISHABLE_KEY` | Kunci publishable Supabase                          |
| `SUPABASE_SECRET_KEY`      | Kunci rahasia, khusus server (tdk untuk di-commit). |
| `SECRET_KEY`               | String acak untuk menandatangani cookie login       |

Membuat `SECRET_KEY`:

```bash
python3 -c "import secrets; print(secrets.token_hex(32))"
```

## Setup Supabase

- Tabel `items`: `id`, `jenis_laporan`, `nama_barang`, `kategori`, `lokasi`,
  `deskripsi`, `kontak`, `status` (boolean), `foto_url`, `user_id`, `created_at`
- Tabel `user`: `id`, `username` (unik), `pass` (hash password, bukan password asli)
- Storage bucket `item-photos` (public) untuk foto barang

## Menjalankan

```bash
python app.py
```

Lalu buka `http://127.0.0.1:5001` di browser.

## Struktur folder

```
app.py             route utama (beranda, upload, detail, ganti status)
auth.py            login, daftar, logout, dan penjaga halaman (login_required)
config.py          koneksi Supabase dan query data barang
db.py              fungsi akses data akun dan status barang
list_page.py       halaman daftar barang dan filter
pixel.py           sprite pixel art yang digambar lewat kode
requirements.txt   daftar dependensi
templates/         halaman HTML (Jinja2)
static/css/        stylesheet
static/images/     gambar
```

## Alur singkat

1. Pengunjung bisa melihat daftar barang tanpa login.
2. Untuk membuka detail barang atau meng-upload laporan, pengguna harus login.
3. Setiap laporan menyimpan `user_id` pembuatnya. Hanya pembuat laporan yang bisa
   mengubah status barang menjadi sudah kembali ke pemiliknya.

## Deployment

Website ini di-deploy di Vercel: <https://lost-found-system-rho-one.vercel.app>

Untuk men-deploy sendiri:

1. Import repository ke Vercel. Vercel mengenali Flask dari `app.py` dan `requirements.txt`.
2. Isi Environment Variables di Project Settings: `SUPABASE_URL`,
   `SUPABASE_PUBLISHABLE_KEY`, `SUPABASE_SECRET_KEY`, dan `SECRET_KEY`.
3. Deploy. Setiap push ke branch `main` akan men-deploy ulang otomatis.

## Demo

Website dapat diakses melalui:
[https://lost-found-system-rho-one.vercel.app](URL-DEMO)

