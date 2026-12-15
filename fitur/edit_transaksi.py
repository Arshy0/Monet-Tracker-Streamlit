import streamlit as st
import pandas as pd
import time
from database.database import edit_data

# logika untuk edit transaksi
def ubah_transaksi(pilih_id, baris_lama):
    with st.form(key=f"form_edit{pilih_id}"):
        edit_tanggal = st.date_input("tanggal", value = pd.to_datetime(baris_lama["tanggal_transaksi"]))
        edit_nama = st.text_input("nama transaksi", value = baris_lama["nama_transaksi"])
        edit_harga = st.number_input("Total Harga (Rp)", min_value = 0, step = 1000, value = int(baris_lama["harga_barang"]))

        list_pembayaran = ["CASH", "QRIS", "TRANSFER"]
        edit_bayar = list_pembayaran.index(baris_lama["jenis_pembayaran"]) if baris_lama["jenis_pembayaran"] in list_pembayaran else 0
        edit_pembayaran = st.selectbox("jenis pembayaran", list_pembayaran, index = edit_bayar)

        list_transaksi = ["Pemasukan", "Pengeluaran"]
        edit_transaksi = list_transaksi.index(baris_lama["jenis_transaksi"]) if baris_lama["jenis_transaksi"] in list_transaksi else 1
        edit_jenis     = st.selectbox("jenis transaksi", list_transaksi, index = edit_transaksi)

        edit_kategori = st.text_input("kategori", value = baris_lama["category_transaksi"])
        edit_note = st.text_area("note", value = baris_lama["note"] if baris_lama["note"] else "")

# tombol button untuk edit transaksi
        if st.form_submit_button("Simpan perubahan", type = "primary"):
            edit_data(
                int(pilih_id),
                str(edit_tanggal),
                edit_nama,
                edit_harga,
                edit_pembayaran,
                edit_jenis,
                edit_kategori,
                edit_note
            )
            st.success(f"Transaksi {pilih_id} Berhasil diperbarui")
            time.sleep(1)
            st.rerun()