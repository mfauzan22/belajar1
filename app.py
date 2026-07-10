import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Aplikasi Streamlit",
    page_icon="🚀",
    layout="wide"
)

# Judul
st.title("🚀 Aplikasi Streamlit Sederhana")
st.write("Selamat datang di aplikasi Streamlit!")

# Sidebar
st.sidebar.header("Menu")
menu = st.sidebar.selectbox(
    "Pilih Menu",
    ["Home", "Kalkulator", "Tentang"]
)

if menu == "Home":
    st.header("Home")

    nama = st.text_input("Masukkan Nama")

    umur = st.number_input(
        "Masukkan Umur",
        min_value=0,
        max_value=120,
        value=20
    )

    if st.button("Tampilkan"):
        st.success(f"Halo {nama}, umur Anda {umur} tahun.")

elif menu == "Kalkulator":
    st.header("Kalkulator Sederhana")

    col1, col2 = st.columns(2)

    with col1:
        angka1 = st.number_input("Angka Pertama", value=0.0)

    with col2:
        angka2 = st.number_input("Angka Kedua", value=0.0)

    operasi = st.selectbox(
        "Operasi",
        ["Tambah", "Kurang", "Kali", "Bagi"]
    )

    if st.button("Hitung"):

        if operasi == "Tambah":
            hasil = angka1 + angka2

        elif operasi == "Kurang":
            hasil = angka1 - angka2

        elif operasi == "Kali":
            hasil = angka1 * angka2

        else:
            if angka2 == 0:
                st.error("Tidak bisa membagi dengan nol.")
                st.stop()
            hasil = angka1 / angka2

        st.success(f"Hasil = {hasil}")

else:
    st.header("Tentang")
    st.info("""
Aplikasi ini dibuat menggunakan:

- Python
- Streamlit
- Mudah dikembangkan menjadi dashboard data, AI, atau aplikasi web.
""")