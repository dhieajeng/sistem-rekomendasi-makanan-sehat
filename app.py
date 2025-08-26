import streamlit as st
from pages.welcome import show_welcome_page
from pages.input import show_input_page
from pages.result import show_result_page
from pages.alokasi_kalori import show_alokasi_kalori_page

# Konfigurasi halaman
st.set_page_config(
    page_title="NutriGuide",
    page_icon="🍎",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Sembunyikan elemen UI yang tidak diperlukan
st.markdown("""
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        [data-testid="stSidebar"] {display: none;}
        [data-testid="collapsedControl"] {display: none;}
        button[title="View fullscreen"] {display: none;}
        .stDeployButton {display: none;}
        section[data-testid="stSidebar"] {display: none;}
        .st-emotion-cache-1y9tyez {display: none !important;}
        .edtmxes15 {display: none !important;}
        body, .main, .stApp, [data-testid="stAppViewContainer"] {
            background-color: #FFFFFF !important;
            color: #212529 !important;
        }
        label, .stTextInput label, .stNumberInput label, .stSelectbox label, .stMultiSelect label, .stSlider label, .stRadio label, .stCheckbox label, .stMarkdown, .stDataFrame, .stTable, .stTable th, .stTable td, .stDataFrame th, .stDataFrame td, .stCaption, .stSubheader, .stHeader, .stText, .stExpander, .stExpanderHeader, .stExpanderContent, .stTabs, .stTabs [data-baseweb="tab"], .stTabs [aria-selected="true"], .stMetric, .stAlert, .stSuccess, .stError, .stWarning, .stInfo, .stForm, .stProgress, .stProgress > div > div, .stButton>button, .stRadio, .stCheckbox, .stSelectbox, .stMultiSelect, .stNumberInput, .stSlider, .stTextInput, .stMarkdown > div > div, .stTable > div, .stTable > div > div, .stTable > div > div > div, .stTable > div > div > div > div, .stTable > div > div > div > div > div, .stTable > div > div > div > div > div > div, .stTable > div > div > div > div > div > div > div, .stTable > div > div > div > div > div > div > div > div {
            color: #212529 !important;
        }
        .stTable, .stDataFrame {
            background-color: #F5F7FB !important;
        }
        .stTable th, .stTable td, .stDataFrame th, .stDataFrame td {
            color: #212529 !important;
            background-color: #F5F7FB !important;
        }
        .stTextInput > div > input, .stNumberInput > div > input, .stSelectbox > div, .stMultiSelect > div, .stSlider > div, .stTextArea > div > textarea {
            color: #212529 !important;
            background-color: #FFFFFF !important;
        }
        /* Border hanya pada field input teks/angka/textarea */
        .stTextInput input,
        .stNumberInput input,
        .stTextArea textarea {
            border: 1px solid #DEE2E6 !important;
            border-radius: 0.3rem !important;
        }
        /* Terapkan border hanya pada field combobox (bukan wrapper) */
        .stSelectbox div[role="combobox"],
        .stMultiSelect div[role="combobox"] {
            border: 1px solid #DEE2E6 !important;
            border-radius: 0.3rem !important;
            background-color: #FFFFFF !important;
        }
        .stTextInput > div > input::placeholder, .stNumberInput > div > input::placeholder, .stTextArea > div > textarea::placeholder {
            color: #b0b3b8 !important;
        }
        .stMarkdown a, .stTable a, .stDataFrame a {
            color: #2E86AB !important;
        }
        .stButton>button {
            width: 100%;
            background-color: #FFFFFF;
            color: #212529;
            padding: 0.5rem 1rem;
            border: 1px solid #DEE2E6;
            border-radius: 0.5rem;
            font-size: 1rem;
            transition: background-color 0.2s, border-color 0.2s, color 0.2s;
        }
        .stButton>button:hover {
            background-color: #2E86AB;
            border-color: #2E86AB;
            color: #FFFFFF;
        }
        /* Styling untuk menu waktu makan - tema terang */
        div[data-testid="stButton"] button {
            background-color: #FFFFFF;
            color: #212529;
            border: 1px solid #DEE2E6;
            transition: all 0.3s ease;
        }
        div[data-testid="stButton"] button:hover {
            background-color: #F1F3F5;
            border-color: #CED4DA;
        }
        div[data-testid="stButton"] button[kind="primary"] {
            background-color: #2E86AB;
            color: #FFFFFF;
            border: 1px solid #2E86AB;
        }
        div[data-testid="stButton"] button[kind="primary"]:hover {
            background-color: #1F6C8E;
            border-color: #1F6C8E;
        }
        /* Styling untuk container menu waktu makan */
        .meal-nav-container {
            background-color: #F5F7FB;
            padding: 1rem;
            border-radius: 0.5rem;
            margin: 1rem 0;
            border: 1px solid #DEE2E6;
            box-shadow: 0 2px 4px rgba(0,0,0,0.08);
        }
        /* Styling untuk kolom menu waktu makan */
        .meal-nav-column {
            padding: 0.5rem;
        }
        h1 {
            font-size: 2.5rem;
            margin-bottom: 2rem;
            color: #2196F3;
            text-align: center;
        }
        h2 {
            font-size: 1.8rem;
            margin-bottom: 1.5rem;
            color: #81C784;
        }
        h3 {
            font-size: 1.5rem;
            margin-bottom: 1rem;
            color: #4CAF50;
        }
        .stMetric {
            background-color: #F5F7FB !important;
            color: #212529 !important;
            padding: 1.5rem !important;
            border-radius: 0.5rem !important;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1) !important;
        }
        .stMetric > div > div {
            color: #212529 !important;
        }
        .stExpander {
            background-color: #F5F7FB;
            border-radius: 0.5rem;
            margin-bottom: 1rem;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        .stForm {
            background-color: #F5F7FB;
            padding: 2rem;
            border-radius: 0.5rem;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        /* Hilangkan border pada wrapper agar tidak membungkus label */
        .stTextInput, .stNumberInput, .stTextArea,
        .stSelectbox, .stSelectBox, .stMultiSelect {
            border: none !important;
            background: transparent !important;
        }
        .stTextInput > div, .stNumberInput > div, .stTextArea > div,
        .stSelectbox > div, .stSelectBox > div, .stMultiSelect > div {
            border: none !important;
            background: transparent !important;
        }
        .stMarkdown {
            color: #212529;
        }
        .stAlert {
            border-radius: 0.5rem;
        }
        .stProgress {
            background-color: #F5F7FB;
            border-radius: 0.5rem;
        }
        .stProgress > div > div {
            background-color: #2196F3;
        }
        .stTabs [data-baseweb="tab-list"] {
            gap: 2rem;
        }
        .stTabs [data-baseweb="tab"] {
            height: 3rem;
            white-space: pre-wrap;
            background-color: #F5F7FB;
            border-radius: 0.5rem;
            gap: 0.5rem;
            padding: 0.5rem 1rem;
            color: #212529;
        }

        /* Perbaikan untuk teks dalam expander */
        .streamlit-expanderHeader {
            color: #2E86AB;
            font-weight: 600;
        }
        .streamlit-expanderContent {
            color: #212529;
        }
    /* Perbaikan untuk teks dalam metric */
    /* Hapus style yang menyebabkan warna metric terlalu terang */
        /* Perbaikan untuk teks dalam selectbox dan multiselect */
        /* Wrapper select transparan agar field terlihat putih */
        .stSelectbox > div, .stMultiSelect > div {
            background-color: transparent !important;
            color: #212529 !important;
            border: none !important;
        }
        .stSelectbox > div:focus, .stMultiSelect > div:focus {
            outline: 2px solid #2E86AB !important;
        }
        /* Input number (usia, tinggi, berat) background putih, teks gelap */
        .stNumberInput > div > input {
            background-color: #fff !important;
            color: #23272B !important;
        }
        /* Selectbox default: non-wrapper, hanya combobox yang punya border */
        .stSelectbox, .stSelectBox, .stSelectbox > div, .stSelectBox > div,
        .stSelectbox [data-baseweb="select"], .stSelectBox [data-baseweb="select"],
        .stSelectbox [data-baseweb="select"] > div, .stSelectBox [data-baseweb="select"] > div {
            color: #212529 !important;
            border: none !important;
            background: transparent !important;
        }
        /* Field combobox area putih + border */
        .stSelectbox [data-baseweb="select"] > div,
        .stSelectBox [data-baseweb="select"] > div,
        .stSelectbox div[role="combobox"],
        .stMultiSelect div[role="combobox"] {
            background-color: #FFFFFF !important;
            color: #212529 !important;
            border: 1px solid #DEE2E6 !important;
            border-radius: 0.3rem !important;
        }
        /* Dropdown popup dan option tema terang */
        .stSelectbox [data-baseweb="popover"], .stSelectBox [data-baseweb="popover"], .stSelectbox [data-baseweb="option"], .stSelectBox [data-baseweb="option"], .stSelectbox [role="listbox"], .stSelectBox [role="listbox"] {
            background-color: #FFFFFF !important;
            color: #212529 !important;
            border: 1px solid #DEE2E6 !important;
        }
        .stSelectbox [data-baseweb="option"]:hover, .stSelectBox [data-baseweb="option"]:hover {
            background-color: #E9F2FF !important;
            color: #0F172A !important;
            border-color: #2E86AB !important;
        }
        /* Perbaikan untuk teks komponen agar gelap */
        .stRadio > div > div,
        .stCheckbox > div > div,
        .stAlert > div > div,
        .stMarkdown > div > div {
            color: #212529 !important;
        }
        /* Perbaikan untuk teks dalam caption */
        .stCaption {
            color: #81C784;
        }
        /* Perbaikan untuk teks dalam subheader */
        .stSubheader {
            color: #81C784;
        }
        /* Perbaikan untuk teks dalam success message */
        .stSuccess {
            color: #2E86AB;
        }
        /* Perbaikan untuk teks dalam error message */
        .stError {
            color: #FF3F33;
        }
        /* Perbaikan untuk teks dalam warning message */
        .stWarning {
            color: #FF3F33;
        }
        /* Perbaikan untuk teks dalam info message */
        .stInfo {
            color: #2E86AB;
        }
        /* Full height untuk halaman home/welcome */
        .stApp, [data-testid="stAppViewContainer"] {
            min-height: 100vh !important;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
        }
        .main, .block-container, [data-testid="stAppViewContainer"] {
            padding-top: 0 !important;
            padding-bottom: 0 !important;
            margin-top: 0 !important;
            margin-bottom: 0 !important;
        }
        @media (max-width: 600px) {
            h1 {
                font-size: 1.5rem !important;
            }
            h2 {
                font-size: 1.2rem !important;
            }
            h3 {
                font-size: 1rem !important;
            }
            .stButton>button, div[data-testid="stButton"] button {
                font-size: 0.95rem !important;
                padding: 0.4rem 0.5rem !important;
            }
            .main, .block-container, [data-testid="stAppViewContainer"] {
                padding-left: 0.5rem !important;
                padding-right: 0.5rem !important;
            }
            .meal-nav-container {
                padding: 0.5rem !important;
            }
            .stMetric {
                padding: 0.7rem !important;
                font-size: 0.95rem !important;
            }
            .stForm {
                padding: 1rem !important;
            }
            .stTabs [data-baseweb="tab"] {
                font-size: 0.95rem !important;
                padding-top: 0.2rem !important;
                padding-bottom: 0.2rem !important;
            }
            label, .stTextInput label, .stNumberInput label, .stSelectbox label, .stMultiSelect label, .stSlider label, .stRadio label, .stCheckbox label {
                font-size: 0.95rem !important;
            }
            .stTextInput > div > input, .stNumberInput > div > input, .stSelectbox > div, .stMultiSelect > div, .stSlider > div, .stTextArea > div > textarea {
                font-size: 0.95rem !important;
            }
            .stTable, .stDataFrame, .stTable th, .stTable td, .stDataFrame th, .stDataFrame td {
                font-size: 0.9rem !important;
            }
        }
        /* Styling khusus tombol primary saja (bukan semua) */
        button:has(span[data-testid="stMarkdownContainer"]:contains("Dapatkan Rekomendasi")),
        .stButton>button[data-kind="primary"],
        div[data-testid="stButton"] button[data-kind="primary"] {
            color: #fff !important;
            background-color: #2E86AB !important;
            border: 1px solid #2E86AB !important;
        }
        button:has(span[data-testid="stMarkdownContainer"]:contains("Dapatkan Rekomendasi")):hover,
        .stButton>button[data-kind="primary"]:hover,
        div[data-testid="stButton"] button[data-kind="primary"]:hover {
            background-color: #1F6C8E !important;
            border-color: #1F6C8E !important;
        }
        /* Default button (non-primary) tema terang */
        .stButton > button, div[data-testid="stButton"] > button {
            color: #212529 !important;
            background-color: #FFFFFF !important;
            border: 1px solid #DEE2E6 !important;
            box-shadow: 0 1px 2px rgba(0,0,0,0.04) !important;
        }
        .stButton > button:hover, div[data-testid="stButton"] > button:hover {
            background: #2E86AB !important;
            border-color: #2E86AB !important;
            color: #FFFFFF !important;
        }
        /* Khusus tombol "Mulai Sekarang" di halaman welcome */
        button:has(span[data-testid="stMarkdownContainer"]:contains("Mulai Sekarang")) {
            background: #FFFFFF !important;
            color: #212529 !important;
            border: 1px solid #DEE2E6 !important;
            box-shadow: 0 1px 2px rgba(0,0,0,0.04) !important;
        }
        button:has(span[data-testid="stMarkdownContainer"]:contains("Mulai Sekarang")):hover {
            background: #2E86AB !important;
            color: #FFFFFF !important;
            border-color: #2E86AB !important;
        }
        /* Button submit form (Lanjut ke Alokasi Kalori): pasif putih, hover biru */
        button[data-testid="stBaseButton-secondaryFormSubmit"] {
            background: #FFFFFF !important;
            color: #212529 !important;
            font-weight: 600 !important;
            box-shadow: 0 1px 2px rgba(0,0,0,0.04) !important;
            border: 1px solid #DEE2E6 !important;
        }
        button[data-testid="stBaseButton-secondaryFormSubmit"]:hover {
            background: #2E86AB !important;
            color: #FFFFFF !important;
            border-color: #2E86AB !important;
        }
        /* Hilangkan elemen kosong dan gap di dalam modal streamlit-modal */
        div[data-modal-container] > div:empty {
            display: none !important;
        }
        div[data-modal-container] {
            padding-top: 0 !important;
            padding-bottom: 0 !important;
        }
        div[data-modal-container] .st-emotion-cache-17lr0tt {
            min-height: 0 !important;
            margin: 0 !important;
            padding: 0 !important;
        }
        /* Gradasi untuk menu waktu makan yang aktif di halaman result */
        button[data-testid^="baseButton-meal_"][data-kind="primary"],
        .meal-nav-column button[type="primary"],
        .meal-nav-column .stButton>button[data-kind="primary"] {
            background: linear-gradient(90deg, #2E86AB 0%, #43A047 100%) !important;
            color: #fff !important;
            font-weight: bold;
            border: none !important;
            box-shadow: 0 2px 8px rgba(33,150,243,0.10);
        }
        .meal-nav-column button[type="primary"]:hover,
        .meal-nav-column .stButton>button[data-kind="primary"]:hover {
            filter: brightness(1.1);
        }
        /* Styling menu waktu makan di halaman result */
        .meal-nav-column .stButton>button {
            border-radius: 0.5rem !important;
            font-weight: bold !important;
            min-height: 44px;
            margin-bottom: 0.5rem;
            box-shadow: 0 2px 8px rgba(46,134,171,0.10);
            border: 1.5px solid #2E86AB !important;
            color: #2E86AB !important;
            background: none !important;
            transition: background 0.2s, color 0.2s;
        }
        .meal-nav-column .stButton>button[data-selected="true"],
        .meal-nav-column .stButton>button.active-meal {
            background: #2E86AB !important;
            color: #FFFFFF !important;
            border: 1px solid #2E86AB !important;
        }
        .meal-nav-column .stButton>button[data-selected="true"]:hover,
        .meal-nav-column .stButton>button.active-meal:hover {
            filter: brightness(1.1);
        }
        /* Custom multiselect badge (alergi/kategori) agar sesuai tema biru/hijau - selector generik */
        .stMultiSelect [data-baseweb="tag"] {
            background-color: #2E86AB !important;
            color: #fff !important;
            border: none !important;
        }
        .stMultiSelect [data-baseweb="tag"] svg {
            color: #fff !important;
        }
        /* Custom number input increment/decrement button: putih saat normal, biru saat hover */
        .stNumberInput button {
            background-color: #fff !important;
            color: #23272B !important;
            border: 1.5px solid transparent !important;
            border-radius: 0.4rem !important;
            transition: background 0.2s, color 0.2s, border 0.2s;
        }
        .stNumberInput button:hover {
            background-color: #2E86AB !important;
            color: #fff !important;
            border: 1.5px solid #2E86AB !important;
        }
        /* Number input: field dan tombol putih, teks gelap */
        .stNumberInput > div {
            background-color: #fff !important;
        }
        .stNumberInput input {
            background-color: #fff !important;
            color: #23272B !important;
        }
    </style>
""", unsafe_allow_html=True)

# Inisialisasi session state
if 'page' not in st.session_state:
    st.session_state.page = 'welcome'

# Tampilkan halaman sesuai state
if st.session_state.page == 'welcome':
    show_welcome_page()
elif st.session_state.page == 'input':
    show_input_page()
elif st.session_state.page == 'alokasi_kalori':
    show_alokasi_kalori_page()
elif st.session_state.page == 'result':
    show_result_page()
