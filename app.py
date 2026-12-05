
import streamlit as st
import math

st.set_page_config(
    page_title="Kalkulator Bangun Ruang",
    page_icon="📐",
    layout="centered"
)

st.title("📐 Kalkulator Bangun Ruang")
st.write("Menghitung Volume dan Luas Permukaan")

bangun = st.selectbox(
    "Pilih Bangun Ruang",
    ["Kubus", "Tabung", "Bola", "Kerucut"]
)

volume = 0
luas = 0

if bangun == "Kubus":
    s = st.number_input("Masukkan panjang sisi", min_value=0.0)

    if st.button("Hitung"):
        if s > 0:
            volume = s ** 3
            luas = 6 * s ** 2
            st.success("Perhitungan Berhasil!")
            st.metric("Volume", f"{volume:.2f}")
            st.metric("Luas Permukaan", f"{luas:.2f}")
        else:
            st.warning("Masukkan ukuran sisi lebih dari 0.")

elif bangun == "Tabung":
    r = st.number_input("Masukkan jari-jari", min_value=0.0)
    t = st.number_input("Masukkan tinggi", min_value=0.0)

    if st.button("Hitung"):
        if r > 0 and t > 0:
            volume = math.pi * r**2 * t
            luas = 2 * math.pi * r * (r + t)
            st.success("Perhitungan Berhasil!")
            st.metric("Volume", f"{volume:.2f}")
            st.metric("Luas Permukaan", f"{luas:.2f}")
        else:
            st.warning("Masukkan ukuran lebih dari 0.")

elif bangun == "Bola":
    r = st.number_input("Masukkan jari-jari", min_value=0.0)

    if st.button("Hitung"):
        if r > 0:
            volume = (4/3) * math.pi * r**3
            luas = 4 * math.pi * r**2
            st.success("Perhitungan Berhasil!")
            st.metric("Volume", f"{volume:.2f}")
            st.metric("Luas Permukaan", f"{luas:.2f}")
        else:
            st.warning("Masukkan jari-jari lebih dari 0.")

elif bangun == "Kerucut":
    r = st.number_input("Masukkan jari-jari", min_value=0.0)
    t = st.number_input("Masukkan tinggi", min_value=0.0)

    if st.button("Hitung"):
        if r > 0 and t > 0:
            garis_pelukis = math.sqrt(r**2 + t**2)
            volume = (1/3) * math.pi * r**2 * t
            luas = math.pi * r * (r + garis_pelukis)
            st.success("Perhitungan Berhasil!")
            st.metric("Volume", f"{volume:.2f}")
            st.metric("Luas Permukaan", f"{luas:.2f}")
        else:
            st.warning("Masukkan ukuran lebih dari 0.")

if st.button("Reset"):
    st.rerun()
