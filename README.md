# Manajemen Keuangan

Aplikasi web pencatatan dan pemantauan arus kas pribadi maupun usaha kecil yang dibangun menggunakan Python, Streamlit, dan SQLite. Aplikasi ini memisahkan modul antarmuka, pengelolaan data, dan penyimpanan database agar kode tetap terstruktur dan mudah dikembangkan.

## Tampilan Aplikasi

### 1. Dashboard Utama & Ringkasan Transaksi
![Dashboard Utama](assest/tabel_keuangan.png)

### 2. Formulir Tambah Transaksi (Sidebar)
![Sidebar Tambah Transaksi](assest/sidebar.png)

### 3. Fitur Edit Transaksi & Grafik Distribusi Pengeluaran
![Edit Transaksi dan Grafik](assest/tabel-edit_data.png)

### 4. Fitur Hapus Transaksi & Pop-up Konfirmasi
![Tab Hapus Transaksi](assest/container_hapus-dan-edit_transaksi.png)

![Pop-up Konfirmasi Hapus](assest/pop-up_hapus-transaksi.png)

## Fitur Utama

* **Input Transaksi (Sidebar)**: Formulir pencatatan pemasukan dan pengeluaran yang dilengkapi pilihan metode pembayaran (`CASH`, `QRIS`, `TRANSFER`), kategori dinamis (termasuk opsi kategori kustom), serta catatan tambahan.
* **Tabel Transaksi & Filter**: Menampilkan seluruh riwayat transaksi dari database SQLite dengan fitur penyaringan berdasarkan **Bulan** dan **Tipe Transaksi** (`Semua`, `Pemasukan`, `Pengeluaran`).
* **Ringkasan Transaksi**: Menghitung total pemasukan, total pengeluaran, dan estimasi laba bersih secara otomatis berdasarkan data yang ditampilkan.
* **Visualisasi Distribusi Pengeluaran**: Grafik donat interaktif (Plotly) untuk melihat proporsi pengeluaran berdasarkan masing-masing kategori.
* **Edit & Hapus Transaksi**:
  * **Edit Data**: Memperbarui detail transaksi tertentu berdasarkan ID dengan formulir yang otomatis terisi data sebelumnya.
  * **Hapus Data**: Menghapus transaksi berdasarkan ID dengan jendela pop-up konfirmasi untuk mencegah penghapusan tidak sengaja.
* **Ekspor CSV**: Mengunduh laporan transaksi ke dalam format file `.csv` langsung dari halaman utama.

## Teknologi yang Digunakan

* **Python 3**
* **Streamlit** – Antarmuka web interaktif
* **SQLite3** – Penyimpanan database lokal (`data_keuangan.db`)
* **Pandas** – Pengolahan dan pemfilteran data tabel
* **Plotly Express** – Visualisasi grafik distribusi pengeluaran

## Struktur Proyek

```text
Project S3/
├── assest/                         # Folder penyimpanan tangkapan layar (screenshot)
│   ├── tabel_keuangan.png
│   ├── sidebar.png
│   ├── tabel-edit_data.png
│   ├── container_hapus-dan-edit_transaksi.png
│   └── pop-up_hapus-transaksi.png
├── dashboard.py                    # Halaman utama dashboard, ringkasan, grafik, dan filter
├── database.py                     # Koneksi SQLite dan operasi CRUD (Create, Read, Update, Delete)
├── tambah_pengeluaran.py           # Modul formulir input transaksi pada sidebar
├── edit_transaksi.py               # Modul formulir pembaruan data transaksi
├── hapus_transaksi.py              # Modul konfirmasi dan penghapusan data transaksi
├── data_keuangan.db                # File database SQLite (otomatis dibuat saat dijalankan)
└── README.md                       # Dokumentasi proyek
```

## Cara Instalasi dan Menjalankan

1. **Pastikan Python sudah terpasang** di komputer Anda.
2. **Instal library yang dibutuhkan** melalui terminal atau command prompt:
   ```bash
   pip install streamlit pandas plotly
   ```
3. **Masuk ke direktori proyek**:
   ```bash
   cd "C:\Project S3"
   ```
4. **Jalankan aplikasi Streamlit**:
   ```bash
   streamlit run dashboard.py
   ```
5. Aplikasi akan terbuka secara otomatis di browser pada alamat `http://localhost:8501`.

## Alur Penggunaan

1. Buka panel **Sidebar** di sebelah kiri untuk menambahkan transaksi baru, lalu klik **Submit**.
2. Gunakan dropdown **Filter Bulan** atau **Filter Tipe** di atas tabel untuk menelusuri riwayat transaksi tertentu.
3. Buka menu **Edit atau Hapus Transaksi** di bawah tabel untuk mengubah detail transaksi atau menghapus baris data melalui jendela konfirmasi.
4. Klik tombol **Ekspor CSV** di pojok kanan atas untuk menyimpan salinan data ke komputer.
