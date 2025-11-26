import streamlit as st

st.title("📘 Kalkulator Sederhana")

# Input bilangan
angka1 = st.number_input("Masukkan angka pertama:", format="%.4f")
angka2 = st.number_input("Masukkan angka kedua:", format="%.4f")

# Pilihan operasi
operasi = st.selectbox(
    "Pilih operasi:",
    ("Tambah (+)", "Kurang (-)", "Kali (×)", "Bagi (÷)")
)

# Tombol Hitung
if st.button("Hitung"):
    if operasi == "Tambah (+)":
        hasil = angka1 + angka2
    elif operasi == "Kurang (-)":
        hasil = angka1 - angka2
    elif operasi == "Kali (×)":
        hasil = angka1 * angka2
    elif operasi == "Bagi (÷)":
        if angka2 != 0:
            hasil = angka1 / angka2
        else:
            st.error("❌ Tidak dapat membagi dengan nol!")
            hasil = None
    
    if hasil is not None:
        st.success(f"**Hasil: {hasil}**")
