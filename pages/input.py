import streamlit as st
from streamlit_modal import Modal
from utils import hitung_bmi, get_bmi_category, kalori_harian
import pandas as pd

def show_input_page():
    st.title("Input Data")
    
    # Ambil data model untuk opsi alergi dan kategori
    df = pd.read_pickle('models/food_data.pkl')
    # Ambil unique allergens (split jika perlu)
    allergens = set()
    for a in df['Allergens'].dropna().unique():
        for item in str(a).split(','):
            allergens.add(item.strip())
    allergens = sorted([a for a in allergens if a and a.lower() != 'tidak_ada'])
    # Ambil unique kategori, filter value 'Category' jika ada
    kategori_list = sorted([k for k in df['Category'].dropna().unique() if k != 'Category'])
    
    # Inisialisasi session state untuk alokasi kalori
    if 'alokasi' not in st.session_state:
        st.session_state.alokasi = {
            'Breakfast': 25,
            'Lunch': 35,
            'Dinner': 30,
            'Snack': 10
        }
    if 'show_allocation' not in st.session_state:
        st.session_state.show_allocation = False
    
    # Form untuk data pribadi (sekalian menampung tombol navigasi agar menyatu dengan container)
    with st.form("input_form"):
        nav_col1, _ = st.columns(2)
        with nav_col1:
            back_home = st.form_submit_button("← Kembali")
        col_kiri, col_kanan = st.columns(2)
        with col_kiri:
            st.subheader("Data Pribadi")
            gender = st.selectbox("Jenis Kelamin", ["Pria", "Wanita"])
            age = st.number_input("Usia", min_value=1, max_value=100, value=25)
            height = st.number_input("Tinggi Badan (cm)", min_value=50, max_value=250, value=170)
            weight = st.number_input("Berat Badan (kg)", min_value=20, max_value=200, value=60)
        with col_kanan:
            st.subheader("Level Aktivitas")
            activity_level = st.selectbox(
                "Level Aktivitas",
                ["sangat_sedikit", "sedikit", "sedang", "aktif", "sangat_aktif"],
                format_func=lambda x: {
                    "sangat_sedikit": "Sangat Sedikit Bergerak",
                    "sedikit": "Sedikit Bergerak",
                    "sedang": "Cukup Aktif",
                    "aktif": "Sangat Aktif",
                    "sangat_aktif": "Ekstra Aktif"
                }[x]
            )
            st.subheader("Alergi dan Kategori Makanan")
            # Mapping kategori ke Indonesia
            kategori_map = {
                'Beverages': 'Minuman',
                'Dairy': 'Susu',
                'Fruits': 'Buah',
                'Meat': 'Daging',
                'Snacks': 'Snack',
                'Grains': 'Biji-bijian',
                'Vegetables': 'Sayuran'
            }
            alergi = st.multiselect(
                "Alergi",
                ["tidak_ada"] + allergens,
                format_func=lambda x: x.replace('_', ' ').title() if x != 'tidak_ada' else 'Tidak Ada'
            )
            kategori_dihindari = st.multiselect(
                "Kategori yang Dihindari",
                ["tidak_ada"] + kategori_list,
                format_func=lambda x: kategori_map.get(x, x.replace('_', ' ').title()) if x != 'tidak_ada' else 'Tidak Ada'
            )
        # Tombol bawah: kiri = Lihat Hasil Terakhir (jika ada), kanan = Lanjut ke Alokasi Kalori
        btn_left, btn_right = st.columns(2)
        with btn_left:
            back_result = False
            if 'calculations' in st.session_state and st.session_state.get('user_data'):
                back_result = st.form_submit_button("Lihat Hasil Terakhir")
        with btn_right:
            lanjut_button = st.form_submit_button("Lanjut ke Alokasi Kalori")
    
    # Aksi navigasi dari tombol dalam form
    if 'back_home' in locals() and back_home:
        st.session_state.page = 'welcome'
        st.rerun()
        return
    if 'back_result' in locals() and back_result:
        st.session_state.page = 'result'
        st.rerun()
        return

    if lanjut_button:
        st.session_state.user_data = {
            'gender': gender,
            'age': age,
            'height': height,
            'weight': weight,
            'activity_level': activity_level,
            'alergi': alergi,
            'kategori_dihindari': kategori_dihindari
        }
        st.session_state.page = 'alokasi_kalori'
        st.rerun()
        return

    # Modal untuk alokasi kalori
    modal = Modal("Atur Alokasi Kalori", key=f"alokasi_modal_{st.session_state.get('user_id', 'default')}")
    if modal.is_open() or st.session_state.get('show_allocation', False):
        with modal.container():
            # Hapus seluruh custom CSS modal, biarkan modal menggunakan style default dari library
            # Preset opsi alokasi kalori (pindahkan ke dalam modal)
            preset_options = {
                'seimbang': {
                    'name': '🍽️ Pola Seimbang',
                    'description': 'Distribusi kalori yang seimbang untuk semua waktu makan',
                    'alokasi': {'Breakfast': 25, 'Lunch': 35, 'Dinner': 30, 'Snack': 10}
                },
                'sarapan_berat': {
                    'name': '🌅 Sarapan Berat',
                    'description': 'Sarapan lebih banyak, makan malam lebih sedikit',
                    'alokasi': {'Breakfast': 35, 'Lunch': 30, 'Dinner': 25, 'Snack': 10}
                },
                'makan_siang_berat': {
                    'name': '🌞 Makan Siang Berat',
                    'description': 'Makan siang sebagai waktu makan utama',
                    'alokasi': {'Breakfast': 20, 'Lunch': 40, 'Dinner': 30, 'Snack': 10}
                },
                'makan_malam_berat': {
                    'name': '🌙 Makan Malam Berat',
                    'description': 'Makan malam sebagai waktu makan utama',
                    'alokasi': {'Breakfast': 20, 'Lunch': 25, 'Dinner': 40, 'Snack': 15}
                },
                'snack_ringan': {
                    'name': '🍎 Snack Ringan',
                    'description': 'Snack minimal, fokus pada 3 waktu makan utama',
                    'alokasi': {'Breakfast': 30, 'Lunch': 35, 'Dinner': 30, 'Snack': 5}
                }
            }
            if 'preset_alokasi' not in st.session_state or st.session_state.preset_alokasi not in preset_options:
                st.session_state.preset_alokasi = 'seimbang'
            preset_labels = [f"{v['name']}" for k,v in preset_options.items()]
            preset_keys = list(preset_options.keys())
            selected_preset_idx = preset_keys.index(st.session_state.preset_alokasi) if st.session_state.preset_alokasi in preset_keys else 0
            # Judul radio manual agar lebih rapat
            st.markdown("<div style='font-size:1.1rem; font-weight:700; margin-bottom:0.2rem; color:#fff;'>Pilih Pola Alokasi Kalori</div>", unsafe_allow_html=True)
            selected_preset = st.radio(
                "Pola",  # label dummy, tidak akan terlihat
                options=preset_keys,
                format_func=lambda x: f"{preset_options[x]['name']} - {preset_options[x]['description']}",
                index=selected_preset_idx,
                horizontal=False,
                label_visibility="collapsed"
            )
            st.session_state.preset_alokasi = selected_preset
            st.session_state.alokasi = preset_options[selected_preset]['alokasi'].copy()
            # Preview kartu persentase
            preview = st.session_state.alokasi
            st.markdown("""
            <div style='margin-bottom:1.2rem; margin-top:0.7rem; display:flex; gap:1rem; justify-content:space-between;'>
                <div style='flex:1; background:#23272B; border-radius:1rem; padding:1.1rem 0.5rem; text-align:center; box-shadow:0 2px 8px rgba(33,150,243,0.07);'>
                    <div style='font-size:1.1rem; color:#81C784; font-weight:600;'>Sarapan</div>
                    <div style='font-size:1.5rem; color:#fff; font-weight:700;'>{}%</div>
                </div>
                <div style='flex:1; background:#23272B; border-radius:1rem; padding:1.1rem 0.5rem; text-align:center; box-shadow:0 2px 8px rgba(33,150,243,0.07);'>
                    <div style='font-size:1.1rem; color:#81C784; font-weight:600;'>Makan Siang</div>
                    <div style='font-size:1.5rem; color:#fff; font-weight:700;'>{}%</div>
                </div>
                <div style='flex:1; background:#23272B; border-radius:1rem; padding:1.1rem 0.5rem; text-align:center; box-shadow:0 2px 8px rgba(33,150,243,0.07);'>
                    <div style='font-size:1.1rem; color:#81C784; font-weight:600;'>Makan Malam</div>
                    <div style='font-size:1.5rem; color:#fff; font-weight:700;'>{}%</div>
                </div>
                <div style='flex:1; background:#23272B; border-radius:1rem; padding:1.1rem 0.5rem; text-align:center; box-shadow:0 2px 8px rgba(33,150,243,0.07);'>
                    <div style='font-size:1.1rem; color:#81C784; font-weight:600;'>Snack</div>
                    <div style='font-size:1.5rem; color:#fff; font-weight:700;'>{}%</div>
                </div>
            </div>
            """.format(
                preview['Breakfast'], preview['Lunch'], preview['Dinner'], preview['Snack']
            ), unsafe_allow_html=True)
            if st.button("Dapatkan Rekomendasi", key="submit_alokasi"):
                bmi = hitung_bmi(weight, height)
                bmi_category = get_bmi_category(bmi)
                kalori = kalori_harian(bmi, weight, gender, age, activity_level, height)
                st.session_state.user_data = {
                    'gender': gender,
                    'age': age,
                    'height': height,
                    'weight': weight,
                    'activity_level': activity_level,
                    'alergi': alergi,
                    'kategori_dihindari': kategori_dihindari,
                    'alokasi_custom': st.session_state.alokasi
                }
                st.session_state.calculations = {
                    'bmi': bmi,
                    'bmi_category': bmi_category,
                    'kalori': kalori
                }
                st.session_state.page = 'result'
                st.session_state.show_allocation = False
                st.rerun()
            st.markdown('</div></div>', unsafe_allow_html=True)
            st.markdown("""
            <style>
            /* Styling warna teks pilihan radio button agar lebih terang */
            div[role='radiogroup'] label,
            div[role='radiogroup'] span,
            div[role='radiogroup'] div[data-testid='stMarkdownContainer'] {
                color: #fff !important;
            }
            </style>
            """, unsafe_allow_html=True)

    # Sinkronisasi state modal dengan tombol X
    if not modal.is_open() and st.session_state.get('show_allocation', False):
        st.session_state.show_allocation = False
        st.rerun() 