import streamlit as st
import re

st.set_page_config(
    page_title="Aplikasi Analisis Teks",
    layout="centered"
)

st.title("Aplikasi Analisis Teks Sederhana")
st.write(
    "Aplikasi untuk menghitung jumlah kata, "
    "karakter, dan paragraf secara otomatis."
)

st.divider()

st.subheader("Masukkan Teks")

teks = st.text_area(
    "Ketik atau tempel teks di bawah ini:",
    height=250,
    placeholder="Masukkan teks yang ingin dianalisis..."
)

if st.button("Analisis Teks", use_container_width=True):

    if teks.strip() == "":
        st.warning("Silakan masukkan teks terlebih dahulu.")

    else:
        kata = re.findall(r'\S+', teks)
        jumlah_kata = len(kata)

        jumlah_karakter = len(teks)

        karakter_tanpa_spasi = len(
            re.sub(r'\s', '', teks)
        )

        paragraf = [
            p for p in re.split(r'\n\s*\n', teks.strip())
            if p.strip()
        ]

        jumlah_paragraf = len(paragraf)

        st.divider()
        st.subheader("Hasil Analisis Teks")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Jumlah Kata", jumlah_kata)
            st.metric("Jumlah Karakter", jumlah_karakter)

        with col2:
            st.metric("Jumlah Paragraf", jumlah_paragraf)
            st.metric(
                "Karakter Tanpa Spasi",
                karakter_tanpa_spasi
            )

        st.success("Teks berhasil dianalisis.")

        with st.expander("Lihat Teks yang Dianalisis"):
            st.write(teks)

if st.button("Reset Teks", use_container_width=True):
    st.rerun()

st.divider()

st.caption("Aplikasi Analisis Teks Sederhana | Python")
