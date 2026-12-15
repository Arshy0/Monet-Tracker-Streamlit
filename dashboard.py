import streamlit as st
import pandas as pd
import plotly.express as px

# Mengimpor fungsi dari seluruh modul terpisah
from database.database import tabel_transaksi, semua_data
from fitur.tambah_pengeluaran import add_pengeluaran
from fitur.edit_transaksi import ubah_transaksi
from fitur.hapus_transaksi import tampilan_hapus

# 1. Konfigurasi halaman melebar (wide)
st.set_page_config(page_title="Manajemen Keuangan", layout="wide")

# Pastikan tabel database tersedia dan tampilkan sidebar input
tabel_transaksi()
add_pengeluaran()

# 2. Ambil seluruh data dari SQLite
df = semua_data()

# --- HEADER & TOMBOL EKSPOR CSV ---
col_header, col_ekspor = st.columns([4, 1])
with col_header:
    st.title("Manajemen Keuangan")
    st.caption("Pantau arus kas, analisis biaya, dan telusuri profil pengeluaran Anda")

with col_ekspor:
    st.write("")
    if not df.empty:
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="📥 Ekspor CSV",
            data=csv,
            file_name="laporan_keuangan.csv",
            mime="text/csv",
            use_container_width=True
        )

st.divider()

# --- TATA LETAK UTAMA (KIRI: TABEL & KELOLA | KANAN: RINGKASAN & CHART) ---
col_kiri, col_kanan = st.columns([2.2, 1], gap="large")

# ================= KOLOM KIRI: BUKU BESAR & EDIT/HAPUS =================
with col_kiri:
    with st.container(border=True):
        st.subheader("Tabel Transaksi")

        if df.empty:
            st.info("Belum ada data transaksi. Silakan tambahkan data melalui sidebar di sebelah kiri.")
        else:
            # Mengubah kolom tanggal menjadi format datetime untuk filter bulan
            df["tanggal_dt"] = pd.to_datetime(df["tanggal_transaksi"])
            df["bulan_tahun"] = df["tanggal_dt"].dt.strftime("%B %Y")

            # Baris Filter Bulan & Filter Tipe
            f_col1, f_col2 = st.columns(2)
            with f_col1:
                daftar_bulan = ["Semua Bulan"] + sorted(df["bulan_tahun"].unique().tolist())
                pilih_bulan = st.selectbox("Filter Bulan", daftar_bulan)
            with f_col2:
                pilih_tipe = st.selectbox("Filter Tipe", ["Semua", "Pemasukan", "Pengeluaran"])

            # Terapkan filter ke DataFrame
            df_tampil = df.copy()
            if pilih_bulan != "Semua Bulan":
                df_tampil = df_tampil[df_tampil["bulan_tahun"] == pilih_bulan]
            if pilih_tipe != "Semua":
                df_tampil = df_tampil[df_tampil["jenis_transaksi"] == pilih_tipe]

            st.caption(f"{len(df_tampil)} transaksi ditampilkan")

            # Rapikan nama kolom yang ditampilkan di tabel
            tabel_bersih = df_tampil[[
                "id", "tanggal_transaksi", "category_transaksi", 
                "nama_transaksi", "jenis_transaksi", "harga_barang", "note"
            ]].rename(columns={
                "id": "ID",
                "tanggal_transaksi": "TANGGAL",
                "category_transaksi": "KATEGORI",
                "nama_transaksi": "DETAIL / TRANSAKSI",
                "jenis_transaksi": "TIPE",
                "harga_barang": "NILAI (RP)",
                "note": "CATATAN"
            })

            st.dataframe(
                tabel_bersih,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "NILAI (RP)": st.column_config.NumberColumn(format="Rp %d")
                }
            )

            # --- MEMANGGIL MODUL EDIT & HAPUS ---
            if not df_tampil.empty:
                st.divider()
                with st.expander("✏️ Edit atau 🗑️ Hapus Transaksi"):
                    # Pilihan ID transaksi beserta nama dan nominal agar mudah dikenali
                    opsi_id = df_tampil["id"].tolist()
                    pilih_id = st.selectbox(
                        "Pilih ID Transaksi yang akan dikelola",
                        opsi_id,
                        format_func=lambda x: f"ID {x} - {df_tampil[df_tampil['id'] == x]['nama_transaksi'].values[0]} (Rp {df_tampil[df_tampil['id'] == x]['harga_barang'].values[0]:,.0f})"
                    )

                    # Mengambil baris data lama sesuai ID yang dipilih
                    baris_lama = df[df["id"] == pilih_id].iloc[0]

                    tab_edit, tab_hapus = st.tabs(["✏️ Edit Data", "🗑️ Hapus Data"])

                    with tab_edit:
                        ubah_transaksi(pilih_id, baris_lama)

                    with tab_hapus:
                        tampilan_hapus(pilih_id, baris_lama)

# ================= KOLOM KANAN: RINGKASAN & DONUT CHART =================
with col_kanan:
    with st.container(border=True):
        st.subheader("Ringkasan Transaksi")

        if df.empty:
            total_pemasukan = 0
            total_pengeluaran = 0
        else:
            total_pemasukan = df_tampil[df_tampil["jenis_transaksi"] == "Pemasukan"]["harga_barang"].sum()
            total_pengeluaran = df_tampil[df_tampil["jenis_transaksi"] == "Pengeluaran"]["harga_barang"].sum()

        laba_bersih = total_pemasukan - total_pengeluaran

        st.metric(label="🟢 Total Pemasukan", value=f"Rp {total_pemasukan:,.0f}".replace(",", "."))
        st.metric(label="🔴 Total Pengeluaran", value=f"Rp {total_pengeluaran:,.0f}".replace(",", "."))
        st.divider()
        st.metric(label="ESTIMASI LABA BERSIH", value=f"Rp {laba_bersih:,.0f}".replace(",", "."))

    with st.container(border=True):
        st.subheader("Distribusi Pengeluaran")

        if not df.empty:
            df_pengeluaran = df_tampil[df_tampil["jenis_transaksi"] == "Pengeluaran"]

            if not df_pengeluaran.empty:
                grup_kategori = df_pengeluaran.groupby("category_transaksi", as_index=False)["harga_barang"].sum()

                fig = px.pie(
                    grup_kategori,
                    values="harga_barang",
                    names="category_transaksi",
                    hole=0.55
                )
                fig.update_traces(textinfo="none")
                fig.update_layout(
                    margin=dict(t=10, b=10, l=10, r=10),
                    height=260,
                    legend=dict(orientation="v", yanchor="middle", y=0.5, xanchor="left", x=1.02)
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Belum ada data pengeluaran untuk ditampilkan pada grafik.")
        else:
            st.info("Grafik akan muncul setelah transaksi ditambahkan.")
