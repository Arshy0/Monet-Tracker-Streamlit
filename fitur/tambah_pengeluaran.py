import streamlit as st
import time
from database.database import tabel_transaksi, tambah_data, semua_data

tabel_transaksi()

def add_pengeluaran():
    with st.sidebar:
        st.header("+ Add new transaction")

        date = st.date_input("Date", value="today", format="YYYY-MM-DD")
        nama_transaksi = st.text_input("Nama Transaksi", placeholder="Masukan Nama transaksi")
        pengeluaran = st.number_input("Total Harga(Rp)",step=1000)
        category_pembayaran = st.selectbox("Jenis pembayaran", [
            "CASH", "QRIS", "TRANSFER"
        ])

        jenis_transaksi = st.selectbox(
            "Jenis Transaksi",
            ["Pemasukan", "Pengeluaran"]
        )

        if jenis_transaksi == "Pemasukan":
            category_transaksi = st.selectbox(
                "Category Transaksi", 
                ["Gaji", "Beasiswa", "Freelance", "Investasi", "dll"]
            )
        else:
            category_transaksi = st.selectbox(
                "Category Transaksi",
                ["Jajan", "Belanja", "Makan", "Transportasi", "dll"]
            )
        if category_transaksi == "dll":
            category_final = st.text_input("Category lainnya", placeholder="Masukan Category Lainnya")
        else:
            category_final = category_transaksi
        
        note = st.text_area("Note", placeholder="(Opsional) Tambahkan note dari transaksi jika ada")

        if st.button("Submit"):
            tambah_data(
                str(date),
                nama_transaksi,
                pengeluaran,
                category_pembayaran,
                jenis_transaksi,
                category_final,
                note)
            st.success("Transaksi berhasil di tambahkan")
            time.sleep(1)
            st.rerun()

df = semua_data()

