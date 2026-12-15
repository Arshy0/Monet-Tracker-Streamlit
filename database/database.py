import sqlite3
import pandas as pd

nama_file = "data_keuangan.db"
def get_koneksi():
    return sqlite3.connect(nama_file)

def tabel_transaksi():
    koneksi = get_koneksi()
    cursor = koneksi.cursor()

    query_transaksi = """
        CREATE TABLE IF NOT EXISTS transaksi (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tanggal_transaksi TEXT,
        nama_transaksi TEXT,
        harga_barang INTEGER,
        jenis_pembayaran TEXT,
        jenis_transaksi TEXT,
        category_transaksi TEXT,
        note TEXT
    )
    """
    cursor.execute(query_transaksi)
    koneksi.commit()
    print("Berhasil membuat tabel transaksi")
    koneksi.close()

def tambah_data(tanggal_transaksi, nama_transaksi, harga_barang, jenis_pembayaran, jenis_transaksi, category_transaksi, note):
    koneksi = get_koneksi()
    cursor = koneksi.cursor()

    query_insert = "INSERT INTO transaksi (tanggal_transaksi, nama_transaksi, harga_barang, jenis_pembayaran, jenis_transaksi, category_transaksi, note) VALUES (?,?,?,?,?,?,?) "
    data_baru = (tanggal_transaksi, nama_transaksi, harga_barang, jenis_pembayaran, jenis_transaksi, category_transaksi, note)

    cursor.execute(query_insert, data_baru)
    koneksi.commit()
    print("insert bisa di tambahkan")
    koneksi.close()

def semua_data():
    koneksi = get_koneksi()
    df = pd.read_sql_query("SELECT * FROM transaksi", koneksi)
    koneksi.close()
    return df

def edit_data(id_transaksi, tanggal_transaksi, nama_transaksi, harga_barang, jenis_pembayaran, jenis_transaksi, category_transaksi, note):
    koneksi = get_koneksi()
    cursor = koneksi.cursor()

    query_update = """
        UPDATE transaksi
        SET tanggal_transaksi = ?,
            nama_transaksi = ?,
            harga_barang = ?,
            jenis_pembayaran = ?,
            jenis_transaksi = ?,
            category_transaksi = ?,
            note = ?
        WHERE id = ?
    """
    data_update = (tanggal_transaksi, nama_transaksi, harga_barang, jenis_pembayaran, jenis_transaksi, category_transaksi, note, id_transaksi)

    cursor.execute(query_update, data_update)
    koneksi.commit()
    print("Data berhasil di update")
    koneksi.close()

def hapus_data(id_transaksi):
    koneksi = get_koneksi()
    cursor = koneksi.cursor()

    query_delete = "DELETE FROM transaksi WHERE id = ?"
    cursor.execute(query_delete, (id_transaksi,))

    koneksi.commit()
    print("Data berhasil dihapus")
    koneksi.close()