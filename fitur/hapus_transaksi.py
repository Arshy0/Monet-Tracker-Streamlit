import streamlit as st
import time
from database.database import hapus_data

@st.dialog("Konfirmasi Hapus Data")
def pop_up_hapus(id_transaksi, nama_transaksi, harga_barang):
    st.write("Apakah anda yakin ingin menghapus transaksi ini?")
    st.info(f"ID {id_transaksi} - {nama_transaksi}, Rp.{harga_barang}")
    st.caption("DATA YANG SUDAH DIHAPUS TIDAK DAPAT DIKEMBALIKAN!!!")

    col_yes, col_batal = st.columns(2)

    with col_yes:
        if st.button("Ya, Hapus Data", type = "primary"):
            hapus_data(int(id_transaksi))
            st.success("TRANSAKSI BERHASIL DI HAPUS!!")
            time.sleep(1)
            st.rerun()
    with col_batal:
        if st.button("Batal"):
            st.rerun()

def tampilan_hapus(pilih_id, baris_lama):
    st.write(f"Transaksi yang dipilih {baris_lama["nama_transaksi"]} Rp.{baris_lama["harga_barang"]:0f}")
    if st.button("Hapus Transaksi", key = f"hapus_form{pilih_id}", type = "primary"):
        pop_up_hapus(
            int(pilih_id),
            baris_lama["nama_transaksi"],
            baris_lama["harga_barang"]
        )