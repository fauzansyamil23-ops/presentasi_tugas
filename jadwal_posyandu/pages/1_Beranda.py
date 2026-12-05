import streamlit as st

st.set_page_config(page_title="Beranda", page_icon="🏠", layout="wide")
st.title("🏠 Beranda")
st.write("Selamat datang di aplikasi Jadwal & Piket Ronda / Keamanan Lingkungan.")

a, b, c = st.columns(3)
a.metric("Total Warga", len(st.session_state.get("warga", [])))
b.metric("Total Jadwal", len(st.session_state.get("jadwal", [])))
c.metric("Total Laporan", len(st.session_state.get("laporan", [])))

st.subheader("Petunjuk Penggunaan")
petunjuk = [
    "Masukkan nama warga melalui halaman Data Warga.",
    "Buat jadwal petugas melalui halaman Jadwal Ronda.",
    "Catat kejadian melalui halaman Laporan Keamanan.",
    "Periksa data pada setiap halaman."
]
for nomor, langkah in enumerate(petunjuk, start=1):
    st.write(f"{nomor}. {langkah}")
st.success("Mari bersama menjaga keamanan lingkungan!")
