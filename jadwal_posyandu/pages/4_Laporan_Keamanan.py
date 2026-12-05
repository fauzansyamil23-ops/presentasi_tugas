import streamlit as st
from datetime import date
from modules import tambah_laporan

st.set_page_config(page_title="Laporan Keamanan", page_icon="📝", layout="wide")
st.title("📝 Laporan Keamanan Lingkungan")
st.write("Catat kondisi atau kejadian yang perlu diketahui warga.")

with st.form("form_laporan"):
    tanggal = st.date_input("Tanggal laporan", value=date.today())
    kategori = st.selectbox("Kategori", [
        "Lingkungan aman", "Lampu jalan mati",
        "Kerusakan fasilitas", "Aktivitas mencurigakan", "Lainnya"
    ])
    lokasi = st.text_input("Lokasi kejadian")
    keterangan = st.text_area("Keterangan laporan")
    kirim = st.form_submit_button("Simpan Laporan")

if kirim:
    if lokasi.strip() == "" or keterangan.strip() == "":
        st.error("Lokasi dan keterangan wajib diisi.")
    else:
        tambah_laporan(st.session_state.laporan, tanggal, kategori, lokasi, keterangan)
        st.success("Laporan berhasil disimpan!")

st.subheader("Riwayat Laporan")
if len(st.session_state.laporan) == 0:
    st.info("Belum ada laporan keamanan.")
else:
    for nomor, item in enumerate(st.session_state.laporan, start=1):
        if item["kategori"] == "Lingkungan aman":
            ikon = "✅"
        elif item["kategori"] == "Lampu jalan mati":
            ikon = "💡"
        elif item["kategori"] == "Kerusakan fasilitas":
            ikon = "🛠️"
        else:
            ikon = "⚠️"
        st.write(f"**{nomor}. {ikon} {item['kategori']}**")
        st.write("Tanggal: " + item["tanggal"])
        st.write("Lokasi: " + item["lokasi"])
        st.write(item["keterangan"])
        st.divider()
