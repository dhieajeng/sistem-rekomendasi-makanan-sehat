# 🍎 NutriGuide - Sistem Rekomendasi Makanan Berbasis Streamlit

## Deskripsi Singkat
NutriGuide adalah aplikasi web berbasis Streamlit yang memberikan rekomendasi makanan sehat berdasarkan profil pengguna dan kebutuhan nutrisi. Aplikasi ini menggunakan model dan data yang sudah diproses (hasil dari Google Colab) dan hanya berfungsi sebagai frontend interaktif untuk user.

## Fitur Utama
- Input data profil pengguna (jenis kelamin, usia, tinggi, berat, aktivitas, alergi, preferensi makanan)
- Pilihan preset alokasi kalori harian (sarapan, makan siang, makan malam, snack)
- Rekomendasi makanan otomatis sesuai kebutuhan kalori dan preferensi
- Tampilan hasil rekomendasi yang informatif dan mudah dipahami
- Navigasi multi-halaman (Welcome, Input, Alokasi Kalori, Hasil)

## Requirement
- Python 3.8+
- Paket yang dibutuhkan (lihat `requirements.txt`)
- File model hasil preprocessing dari Google Colab di folder `models/`:
  - `food_data.pkl`
  - `scaler.joblib`
  - `similarity_matrix.joblib`

## Cara Instalasi & Setup

1. **Clone repository ini**
   ```bash
   git clone <url-repo-anda>
   cd fixbug-front-end-streamlit
   ```

2. **(Opsional) Buat dan aktifkan virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Mac/Linux
   source venv/bin/activate
   ```

3. **Install semua dependensi**
   ```bash
   pip install -r requirements.txt
   ```

4. **Pastikan file model sudah tersedia di folder `models/`**
   - `food_data.pkl`
   - `scaler.joblib`
   - `similarity_matrix.joblib`

5. **Jalankan aplikasi Streamlit**
   ```bash
   streamlit run app.py
   ```
   Aplikasi akan berjalan di browser pada alamat: [http://localhost:8501](http://localhost:8501)

6. **(Opsional) Reset cache Streamlit**
   ```bash
   streamlit cache clear
   ```

## Catatan
- Aplikasi ini hanya frontend, tidak melakukan training atau preprocessing model.
- Untuk update model/data, lakukan preprocessing di Google Colab lalu upload file model ke folder `models/`.
- Jika ada error terkait file model, pastikan file sudah benar dan sesuai format.

---

