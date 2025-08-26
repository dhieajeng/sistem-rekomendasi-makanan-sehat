import streamlit as st

def show_welcome_page():
    st.title("Selamat Datang di Aplikasi Rekomendasi Makanan")
    
    # Jika user sudah pernah menghasilkan rekomendasi, tampilkan tombol cepat di atas
    if 'calculations' in st.session_state and st.session_state.get('user_data'):
        if st.button("Lihat Hasil Rekomendasi Terakhir", use_container_width=True):
            st.session_state.page = 'result'
            st.rerun()

    st.markdown("""
    Aplikasi ini akan membantu Anda mendapatkan rekomendasi makanan yang sesuai dengan kebutuhan nutrisi Anda.
    
    ### Fitur Utama:
    - Perhitungan BMI dan kebutuhan kalori harian
    - Rekomendasi makanan berdasarkan:
        - Waktu makan (Sarapan, Makan Siang, Makan Malam, Snack)
        - Kebutuhan kalori
        - Alergi dan preferensi makanan
    - Informasi nutrisi lengkap untuk setiap rekomendasi
    
    ### Cara Penggunaan:
    1. Klik tombol "Mulai Sekarang" di bawah
    2. Masukkan data pribadi Anda (jenis kelamin, usia, tinggi, berat badan)
    3. Pilih tingkat aktivitas dan batasan makanan
    4. Dapatkan rekomendasi makanan yang sesuai dengan kebutuhan Anda
    """)
    
    if st.button("Mulai Sekarang", use_container_width=True):
        st.session_state.page = 'input'
        st.rerun()

    