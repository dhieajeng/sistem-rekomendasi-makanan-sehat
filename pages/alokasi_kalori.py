import streamlit as st
from utils import hitung_bmi, get_bmi_category, kalori_harian

def show_alokasi_kalori_page():
    # Redirect otomatis ke halaman input jika user_data belum ada
    if 'user_data' not in st.session_state:
        st.session_state.page = 'input'
        st.rerun()

    st.title("Atur Alokasi Kalori")
    # Tombol back tepat di bawah judul, pojok kiri
    nav_left, _ = st.columns([1, 3])
    with nav_left:
        if st.button("← Kembali ke Input", use_container_width=True):
            st.session_state.page = 'input'
            st.rerun()
    if 'alokasi' not in st.session_state:
        st.session_state.alokasi = {
            'Breakfast': 25,
            'Lunch': 35,
            'Dinner': 30,
            'Snack': 10
        }
    if 'preset_alokasi' not in st.session_state:
        st.session_state.preset_alokasi = 'seimbang'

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
    preset_keys = list(preset_options.keys())
    selected_preset_idx = preset_keys.index(st.session_state.preset_alokasi) if st.session_state.preset_alokasi in preset_keys else 0

    st.markdown("<div style='font-size:1.1rem; font-weight:700; margin-bottom:0.2rem; color:#212529;'>Pilih Pola Alokasi Kalori</div>", unsafe_allow_html=True)
    selected_preset = st.radio(
        "Pola",
        options=preset_keys,
        format_func=lambda x: f"{preset_options[x]['name']} - {preset_options[x]['description']}",
        index=selected_preset_idx,
        horizontal=False,
        label_visibility="collapsed"
    )
    st.session_state.preset_alokasi = selected_preset
    st.session_state.alokasi = preset_options[selected_preset]['alokasi'].copy()
    preview = st.session_state.alokasi
    st.markdown(f"""
    <div style='margin-bottom:1.2rem; margin-top:0.7rem; display:flex; gap:1rem; justify-content:space-between;'>
        <div style='flex:1; background:#F8F9FA; border:1px solid #DEE2E6; border-radius:1rem; padding:1.1rem 0.5rem; text-align:center; box-shadow:0 2px 6px rgba(0,0,0,0.06);'>
            <div style='font-size:1.1rem; color:#2E86AB; font-weight:600;'>Sarapan</div>
            <div style='font-size:1.5rem; color:#212529; font-weight:700;'>{preview['Breakfast']}%</div>
        </div>
        <div style='flex:1; background:#F8F9FA; border:1px solid #DEE2E6; border-radius:1rem; padding:1.1rem 0.5rem; text-align:center; box-shadow:0 2px 6px rgba(0,0,0,0.06);'>
            <div style='font-size:1.1rem; color:#2E86AB; font-weight:600;'>Makan Siang</div>
            <div style='font-size:1.5rem; color:#212529; font-weight:700;'>{preview['Lunch']}%</div>
        </div>
        <div style='flex:1; background:#F8F9FA; border:1px solid #DEE2E6; border-radius:1rem; padding:1.1rem 0.5rem; text-align:center; box-shadow:0 2px 6px rgba(0,0,0,0.06);'>
            <div style='font-size:1.1rem; color:#2E86AB; font-weight:600;'>Makan Malam</div>
            <div style='font-size:1.5rem; color:#212529; font-weight:700;'>{preview['Dinner']}%</div>
        </div>
        <div style='flex:1; background:#F8F9FA; border:1px solid #DEE2E6; border-radius:1rem; padding:1.1rem 0.5rem; text-align:center; box-shadow:0 2px 6px rgba(0,0,0,0.06);'>
            <div style='font-size:1.1rem; color:#2E86AB; font-weight:600;'>Snack</div>
            <div style='font-size:1.5rem; color:#212529; font-weight:700;'>{preview['Snack']}%</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Tombol aksi utama di bawah
    if st.button("Dapatkan Rekomendasi", use_container_width=True):
            # Simpan preset ke user_data
            st.session_state.user_data['alokasi_custom'] = st.session_state.alokasi
            # Hitung BMI dan kalori
            weight = st.session_state.user_data['weight']
            height = st.session_state.user_data['height']
            gender = st.session_state.user_data['gender']
            age = st.session_state.user_data['age']
            activity_level = st.session_state.user_data['activity_level']
            bmi = hitung_bmi(weight, height)
            bmi_category = get_bmi_category(bmi)
            kalori = kalori_harian(bmi, weight, gender, age, activity_level, height)
            st.session_state.calculations = {
                'bmi': bmi,
                'bmi_category': bmi_category,
                'kalori': kalori
            }
            st.session_state.page = 'result'
            st.success("Alokasi kalori berhasil disimpan! Menuju halaman hasil...")
            st.rerun()

    st.markdown("""
    <style>
    div[role='radiogroup'] label,
    div[role='radiogroup'] span,
    div[role='radiogroup'] div[data-testid='stMarkdownContainer'] {
        color: #212529 !important;
    }
    </style>
    """, unsafe_allow_html=True)
