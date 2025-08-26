import streamlit as st
import pandas as pd
from utils import alokasi_kalori, get_recommendations
import altair as alt

def show_navigation():
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🏠 NutriGuide", use_container_width=True):
            st.session_state.page = 'welcome'
            st.rerun()
    with col2:
        if st.button("📝 Input Data", use_container_width=True):
            st.session_state.page = 'input'
            st.rerun()

def show_nutrition_info():
    # Tambahkan CSS agar metric value dan label lebih kontras
    st.markdown("""
    <style>
    [data-testid="stMetric"] div[data-testid="stMetricValue"] {
        color: #212529 !important;
        font-weight: 700;
    }
    [data-testid="stMetric"] div[data-testid="stMetricLabel"] {
        color: #2E86AB !important;
        font-weight: 600;
    }
    </style>
    """, unsafe_allow_html=True)
    st.subheader("Informasi Nutrisi")
    
    # Tampilkan informasi BMI dan kalori
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div style='background:#F5F7FB;border-radius:12px;padding:1.2rem 1rem;box-shadow:0 2px 8px rgba(46,134,171,0.10);margin-bottom:1rem;'>
            <div style='font-size:1.1rem;color:#2E86AB !important;font-weight:600;'>BMI</div>
            <div style='font-size:2.2rem;color:#212529 !important;'>{st.session_state.calculations['bmi']:.1f}</div>
            <div style='font-size:1rem;color:#212529 !important;'>Kategori: {st.session_state.calculations['bmi_category']}</div>
        </div>
        """, unsafe_allow_html=True)
        # Indikator visual BMI
        bmi = st.session_state.calculations['bmi']
        bmi_min, bmi_max = 10, 40
        bmi_pos = min(max((bmi-bmi_min)/(bmi_max-bmi_min), 0), 1) * 100
        st.markdown(f"""
        <div style='margin-top:0.5rem;margin-bottom:0.5rem;'>
            <div style='position:relative;height:12px;background:linear-gradient(90deg,#2196F3 0%,#4CAF50 33%,#FFC107 66%,#FF3F33 100%);border-radius:6px;'>
                <div style='position:absolute;left:{bmi_pos}%;top:-6px;width:2px;height:24px;background:#fff;border-radius:2px;box-shadow:0 0 6px #0002;'></div>
            </div>
            <div style='display:flex;justify-content:space-between;font-size:0.8rem;color:#aaa;margin-top:2px;'>
                <span>Kurus</span><span>Normal</span><span>Overweight</span><span>Obesitas</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div style='background:#F5F7FB;border-radius:12px;padding:1.2rem 1rem;box-shadow:0 2px 8px rgba(46,134,171,0.10);margin-bottom:1rem;'>
            <div style='font-size:1.1rem;color:#2E86AB !important;font-weight:600;'>Kebutuhan Kalori Harian</div>
            <div style='font-size:2.2rem;color:#212529 !important;'>{st.session_state.calculations['kalori']:.0f} kkal</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Alokasi kalori per waktu makan
    kalori_per_waktu = alokasi_kalori(
        st.session_state.calculations['kalori'],
        st.session_state.user_data.get('alokasi_custom')
    )
    
    # Tampilkan grafik alokasi kalori
    st.subheader("Alokasi Kalori per Waktu Makan")
    chart_data = pd.DataFrame({
        'Waktu Makan': list(kalori_per_waktu.keys()),
        'Kalori': list(kalori_per_waktu.values())
    })
    # Palet Breeze: biru & hijau cerah
    color_map = {
        'Breakfast': '#2E86AB',  # primary biru
        'Lunch': '#43A047',      # hijau success
        'Dinner': '#1F6C8E',     # biru lebih gelap
        'Snack': '#81C784'       # hijau muda
    }
    chart_data['Color'] = [color_map.get(wm, '#2196F3') for wm in chart_data['Waktu Makan']]
    bar = alt.Chart(chart_data).mark_bar(
        cornerRadiusTopLeft=10,
        cornerRadiusTopRight=10
    ).encode(
        x=alt.X('Waktu Makan', sort=list(kalori_per_waktu.keys()), axis=alt.Axis(labelColor=None, title=None)),
        y=alt.Y('Kalori', axis=alt.Axis(labelColor=None, title='Kalori', titleColor=None)),
        color=alt.Color('Waktu Makan', scale=alt.Scale(domain=list(color_map.keys()), range=list(color_map.values())), legend=None),
        tooltip=['Waktu Makan', alt.Tooltip('Kalori', format='.0f')]
    ).properties(
        height=280,
        width=420,
        background='#FFFFFF'
    ).configure_axis(
        labelColor='#212529',
        titleColor='#212529',
        grid=True,
        gridColor='#E5E7EB'
    ).configure_view(
        stroke='transparent'
    )
    st.altair_chart(bar, use_container_width=True)
    
    # Tampilkan tabel alokasi kalori
    st.subheader("Detail Alokasi Kalori")
    alokasi_custom = st.session_state.user_data.get('alokasi_custom', {
        'Breakfast': 25,
        'Lunch': 35,
        'Dinner': 30,
        'Snack': 10
    })
    kalori_df = pd.DataFrame({
        'Waktu Makan': list(kalori_per_waktu.keys()),
        'Kalori': [f"{kalori:.0f} kkal" for kalori in kalori_per_waktu.values()],
        'Persentase': [f"{persen:.0f}%" for persen in alokasi_custom.values()]
    })
    # HTML custom untuk tabel cantik
    table_html = """
    <style>
    .custom-table {
        width: 100%;
        border-collapse: separate;
        border-spacing: 0;
        background: #F5F7FB;
        border-radius: 12px;
        overflow: hidden;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(46,134,171,0.10);
    }
    .custom-table th {
        background: #2E86AB;
        color: #FFFFFF;
        font-weight: bold;
        padding: 0.7rem 0.5rem;
        border-bottom: 2px solid #E5E7EB;
        text-align: left;
        font-size: 1rem;
    }
    .custom-table td {
        color: #212529;
        padding: 0.6rem 0.5rem;
        border-bottom: 1px solid #E5E7EB;
        font-size: 0.98rem;
        background: #FFFFFF;
    }
    .custom-table tr:last-child td {
        border-bottom: none;
    }
    .custom-table tr:hover td {
        background: #E9F2FF;
        color: #0F172A;
        transition: background 0.2s, color 0.2s;
    }
    </style>
    <table class="custom-table">
        <thead>
            <tr>
                <th>Waktu Makan</th>
                <th>Kalori</th>
                <th>Persentase</th>
            </tr>
        </thead>
        <tbody>
    """
    for i, row in kalori_df.iterrows():
        table_html += f"<tr><td>{row['Waktu Makan']}</td><td>{row['Kalori']}</td><td>{row['Persentase']}</td></tr>"
    table_html += """
        </tbody>
    </table>
    """
    st.markdown(table_html, unsafe_allow_html=True)

def show_food_recommendations():
    st.subheader("Rekomendasi Makanan")
    
    # Inisialisasi session state untuk waktu makan yang aktif
    if 'active_meal' not in st.session_state:
        st.session_state.active_meal = 'Breakfast'
    
    # Buat kolom untuk menu waktu makan
    st.markdown(
        """
        <style>
        .active-meal-nav, .active-meal-nav * { color: #FFFFFF !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    meal_cols = st.columns(4)
    meal_types = {
        'Breakfast': '🌅 Sarapan',
        'Lunch': '🌞 Makan Siang',
        'Dinner': '🌙 Makan Malam',
        'Snack': '🍎 Snack'
    }
    
    # Tampilkan tombol/menu untuk setiap waktu makan
    for col, (meal_type, meal_label) in zip(meal_cols, meal_types.items()):
        with col:
            if st.session_state.active_meal == meal_type:
                st.markdown(f"""
                <div class="active-meal-nav" style="
                    background: #2E86AB;
                    color: #FFFFFF !important;
                    font-weight: 700;
                    border-radius: 0.5rem;
                    padding: 0.7rem 0;
                    text-align: center;
                    box-shadow: 0 2px 8px rgba(46,134,171,0.15);
                    margin-bottom: 0.5rem;
                    min-height: 44px;
                    border: 1px solid #2E86AB;
                ">
                    <span>{meal_label}</span>
                </div>
                """, unsafe_allow_html=True)
            else:
                if st.button(meal_label, key=f"meal_{meal_type}", use_container_width=True):
                    st.session_state.active_meal = meal_type
                    st.rerun()
    
    # Load model dan dapatkan rekomendasi
    try:
        df = pd.read_pickle('models/food_data.pkl')
        kalori_per_waktu = alokasi_kalori(
            st.session_state.calculations['kalori'],
            st.session_state.user_data.get('alokasi_custom')
        )
        
        # Tampilkan rekomendasi untuk waktu makan yang aktif
        st.write(f"Target kalori: {kalori_per_waktu[st.session_state.active_meal]:.0f} kkal")
        
        recommendations = get_recommendations(
            df,
            st.session_state.active_meal,
            kalori_per_waktu[st.session_state.active_meal],
            st.session_state.user_data['alergi'],
            st.session_state.user_data['kategori_dihindari']
        )
        
        if not recommendations.empty:
            for _, row in recommendations.iterrows():
                st.markdown(f"""
                <div style='background:#FFFFFF; border:1px solid #E5E7EB; border-radius:0.9rem; box-shadow:0 2px 8px rgba(46,134,171,0.08); padding:1.2rem 1rem; margin-bottom:1.2rem;'>
                    <div style='font-size:1.2rem; font-weight:700; color:#0F172A; margin-bottom:0.2rem;'>{row['Food_Item']}</div>
                    <ul style='margin:0.4rem 0 0.7rem; padding-left:1.2rem;'>
                        {''.join([f"<li style='color:#212529; font-size:1rem;'>{d}</li>" for d in row['Food_Details']])}
                    </ul>
                    <div style='display:flex; gap:1rem; margin-top:0.8rem; background:#F5F7FB; border:1px solid #E5E7EB; border-radius:0.6rem; padding:0.8rem 1rem; justify-content:space-between;'>
                        <div style='font-size:0.95rem; color:#2E86AB;'><b>Kalori</b><br><span style='color:#0F172A; font-weight:600;'>{row['Calories (kcal)']:.0f} kkal</span></div>
                        <div style='font-size:0.95rem; color:#2E86AB;'><b>Protein</b><br><span style='color:#0F172A; font-weight:600;'>{row['Protein (g)']:.1f} g</span></div>
                        <div style='font-size:0.95rem; color:#2E86AB;'><b>Karbohidrat</b><br><span style='color:#0F172A; font-weight:600;'>{row['Carbohydrates (g)']:.1f} g</span></div>
                        <div style='font-size:0.95rem; color:#2E86AB;'><b>Lemak</b><br><span style='color:#0F172A; font-weight:600;'>{row['Fat (g)']:.1f} g</span></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.write("Tidak ada rekomendasi yang sesuai dengan kriteria yang diberikan.")
            
    except Exception as e:
        st.error(f"Error saat memuat model: {str(e)}")
        st.write("Pastikan file model tersedia di folder 'models'")

def show_result_page():
    st.title("Hasil Rekomendasi Makanan")
    show_navigation()
    
    if 'calculations' not in st.session_state:
        st.warning("Silakan input data terlebih dahulu")
        if st.button("Input Data"):
            st.session_state.page = 'input'
            st.rerun()
        return
    
    # Buat dua tab untuk informasi nutrisi dan rekomendasi makanan
    tab1, tab2 = st.tabs(["📊 Informasi Nutrisi", "🍽️ Rekomendasi Makanan"])
    
    with tab1:
        show_nutrition_info()
    
    with tab2:
        show_food_recommendations() 