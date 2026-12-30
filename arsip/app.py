import streamlit as st
import time
import base64
from predictor import predict

# Konfigurasi halaman
st.set_page_config(
    page_title="Soil Intelligence Dashboard",
    page_icon="🌱",
    layout="centered"
)

# Fungsi untuk mengencode gambar ke base64
def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

# CSS inline untuk styling modern dengan background jungle
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    .main {{
        font-family: 'Inter', sans-serif;
    }}
    
    /* BACKGROUND DENGAN GAMBAR JUNGLE */
    .stApp {{
        background: linear-gradient(rgba(0, 0, 0, 0.50), rgba(0, 0, 0, 0.75)),
                    url("data:image/jpeg;base64,{get_base64_of_bin_file('jungle.jpeg')}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }}
    
    .title-container {{
        text-align: center;
        padding: 2rem 0;
        animation: fadeInScale 1.5s ease-out;
        background: linear-gradient(135deg, rgba(26, 63, 26, 0.9) 0%, rgba(45, 90, 45, 0.9) 100%);
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(10px);
    }}
    
    @keyframes fadeInScale {{
        0% {{ opacity: 0; transform: scale(0.8); }}
        100% {{ opacity: 1; transform: scale(1); }}
    }}
    
    .main-title {{
        font-size: 3rem;
        font-weight: 700;
        color: #e8f5e8;
        margin-bottom: 0.5rem;
        letter-spacing: -0.5px;
    }}
    
    .subtitle {{
        font-size: 1.2rem;
        font-weight: 300;
        color: #a8d5a8;
        opacity: 0.9;
    }}
    
    .section-title {{
        font-size: 1.5rem;
        font-weight: 600;
        color: #e8f5e8;
        margin-bottom: 1.5rem;
        text-align: center;
    }}
    
    .slider-label {{
        font-weight: 500;
        color: #e8f5e8;
        margin-bottom: 0.5rem;
        display: block;
    }}
    
    .input-row {{
        display: flex;
        align-items: center;
        gap: 1rem;
        margin-top: 0.5rem;
    }}
    
    .slider-wrapper {{
        flex: 1;
    }}
    
    .number-input {{
        width: 120px;
    }}
    
    /* STYLING SLIDER DENGAN GRADIASI COKLAT TANAH KE HIJAU */
    .stSlider > div > div > div {{
        background: linear-gradient(90deg, #8B4513 0%, #A0522D 25%, #2E8B57 75%, #228B22 100%) !important;
    }}
    
    .stSlider > div > div > div > div {{
        background-color: #1a3f1a !important;
        border: 2px solid #ffffff !important;
    }}
    
    /* STYLING TOMBOL PREDICT */
    .stButton > button {{
        background: linear-gradient(135deg, #1a3f1a 0%, #2d5a2d 100%) !important;
        color: white !important;
        border: none !important;
        padding: 1rem 2rem !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        border-radius: 10px !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
        width: 100% !important;
        margin-top: 1rem !important;
    }}
    
    .stButton > button:hover {{
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(45, 90, 45, 0.3) !important;
        background: linear-gradient(135deg, #2d5a2d 0%, #3a7a3a 100%) !important;
    }}
    
    .stButton > button:active {{
        transform: translateY(0) !important;
    }}
    
    @keyframes slideUp {{
        0% {{ opacity: 0; transform: translateY(20px); }}
        100% {{ opacity: 1; transform: translateY(0); }}
    }}
    
    .result-title {{
        font-size: 1.8rem;
        font-weight: 600;
        color: #e8f5e8;
        margin-bottom: 1rem;
        text-align: center;
    }}
    
    .nitrogen-value {{
        font-size: 4rem;
        font-weight: 700;
        text-align: center;
        color: #7cfc00;
        margin: 1rem 0;
        text-shadow: 0 0 20px rgba(124, 252, 0, 0.3);
    }}
    
    .category-card {{
        background: rgba(255, 255, 255, 0.15);
        padding: 1.5rem;
        border-radius: 10px;
        margin-top: 1.5rem;
        border-left: 4px solid;
        backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }}
    
    .category-title {{
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
        color: #e8f5e8;
    }}
    
    .category-desc {{
        font-size: 1rem;
        opacity: 0.9;
        margin-bottom: 1rem;
        color: #e8f5e8;
    }}
    
    .tips-section {{
        background: rgba(255, 255, 255, 0.1);
        padding: 1rem;
        border-radius: 8px;
        border-left: 3px solid #7cfc00;
    }}
    
    .tips-title {{
        font-weight: 600;
        margin-bottom: 0.5rem;
        color: #a8d5a8;
    }}
    
    /* Styling untuk number input agar kontras dengan background */
    .stNumberInput > div > div > input {{
        background: rgba(255, 255, 255, 0.9) !important;
        color: #000 !important;
    }}
</style>
""", unsafe_allow_html=True)

# Header dengan animasi
st.markdown("""
<div class="title-container">
    <div class="main-title">Soil Intelligence Dashboard</div>
    <div class="subtitle">Smart Nitrogen Prediction Powered by Random Forest</div>
</div>
""", unsafe_allow_html=True)

# Section input parameters
st.markdown('<div class="section-title">Soil Parameter Input</div>', unsafe_allow_html=True)

# Konfigurasi slider untuk setiap variabel
slider_configs = {
    'air_temp': {'min': 13.89, 'max': 38.02, 'label': 'Air Temperature (°C)', 'step': 0.1},
    'wind_speed': {'min': 1.41, 'max': 19.85, 'label': 'Wind Speed (Km/h)', 'step': 0.1},
    'pressure': {'min': 101.00, 'max': 101.86, 'label': 'Pressure (KPa)', 'step': 0.01},
    'k': {'min': 5.00, 'max': 85.00, 'label': 'Potassium (K)', 'step': 0.1}
}

# Inisialisasi session state untuk nilai input
if 'air_temp' not in st.session_state:
    st.session_state.air_temp = 25.0
if 'wind_speed' not in st.session_state:
    st.session_state.wind_speed = 10.0
if 'pressure' not in st.session_state:
    st.session_state.pressure = 101.0
if 'k' not in st.session_state:
    st.session_state.k = 5.0

# Fungsi untuk update nilai dari slider
def update_air_temp():
    st.session_state.air_temp_slider = st.session_state.air_temp_input

def update_wind_speed():
    st.session_state.wind_speed_slider = st.session_state.wind_speed_input

def update_pressure():
    st.session_state.pressure_slider = st.session_state.pressure_input

def update_k():
    st.session_state.k_slider = st.session_state.k_input

# Container untuk input parameters dengan background transparan
with st.container():
    st.markdown('<div class="slider-container">', unsafe_allow_html=True)
    
    # Input untuk Air Temperature
    col1, col2 = st.columns([3, 1])
    with col1:
        air_temp = st.slider(
            'Air Temperature (°C)',
            min_value=slider_configs['air_temp']['min'],
            max_value=slider_configs['air_temp']['max'],
            value=st.session_state.air_temp,
            step=slider_configs['air_temp']['step'],
            key='air_temp_slider'
        )
    with col2:
        air_temp_input = st.number_input(
            'Value',
            min_value=slider_configs['air_temp']['min'],
            max_value=slider_configs['air_temp']['max'],
            value=air_temp,
            step=slider_configs['air_temp']['step'],
            key='air_temp_input',
            on_change=update_air_temp,
            label_visibility="collapsed"
        )

    # Input untuk Wind Speed
    col1, col2 = st.columns([3, 1])
    with col1:
        wind_speed = st.slider(
            'Wind Speed (Km/h)',
            min_value=slider_configs['wind_speed']['min'],
            max_value=slider_configs['wind_speed']['max'],
            value=st.session_state.wind_speed,
            step=slider_configs['wind_speed']['step'],
            key='wind_speed_slider'
        )
    with col2:
        wind_speed_input = st.number_input(
            'Value',
            min_value=slider_configs['wind_speed']['min'],
            max_value=slider_configs['wind_speed']['max'],
            value=wind_speed,
            step=slider_configs['wind_speed']['step'],
            key='wind_speed_input',
            on_change=update_wind_speed,
            label_visibility="collapsed"
        )

    # Input untuk Pressure
    col1, col2 = st.columns([3, 1])
    with col1:
        pressure = st.slider(
            'Pressure (KPa)',
            min_value=slider_configs['pressure']['min'],
            max_value=slider_configs['pressure']['max'],
            value=st.session_state.pressure,
            step=slider_configs['pressure']['step'],
            key='pressure_slider'
        )
    with col2:
        pressure_input = st.number_input(
            'Value',
            min_value=slider_configs['pressure']['min'],
            max_value=slider_configs['pressure']['max'],
            value=pressure,
            step=slider_configs['pressure']['step'],
            key='pressure_input',
            on_change=update_pressure,
            label_visibility="collapsed"
        )

    # Input untuk K
    col1, col2 = st.columns([3, 1])
    with col1:
        k = st.slider(
            'Potassium (K)',
            min_value=slider_configs['k']['min'],
            max_value=slider_configs['k']['max'],
            value=st.session_state.k,
            step=slider_configs['k']['step'],
            key='k_slider'
        )
    with col2:
        k_input = st.number_input(
            'Value',
            min_value=slider_configs['k']['min'],
            max_value=slider_configs['k']['max'],
            value=k,
            step=slider_configs['k']['step'],
            key='k_input',
            on_change=update_k,
            label_visibility="collapsed"
        )

    st.markdown('</div>', unsafe_allow_html=True)

# Hitung variabel interaksi
temp_pressure_interaction = air_temp * pressure
k_n_ratio = k / (air_temp + 1e-5)

# Tombol predict dengan styling khusus
predict_clicked = st.button('Predict Nitrogen Levels', key='predict', use_container_width=True)

# Fungsi untuk animasi count-up
def animate_value(target_value, duration=2.0):
    placeholder = st.empty()
    start_value = 0
    steps = 50
    step_duration = duration / steps
    
    for step in range(steps + 1):
        current_value = start_value + (target_value - start_value) * (step / steps)
        placeholder.markdown(f'<div class="nitrogen-value">{current_value:.1f}</div>', unsafe_allow_html=True)
        time.sleep(step_duration)
    
    return placeholder

# Fungsi untuk mendapatkan kategori dan rekomendasi
def get_nitrogen_category(n_value):
    categories = {
        'Very Poor Nitrogen Soil': {'range': (0, 20), 'color': '#ff6b6b'},
        'Low Nitrogen Soil': {'range': (21, 50), 'color': '#ffa726'},
        'Moderate Nitrogen Soil (Optimal Range)': {'range': (51, 90), 'color': '#4caf50'},
        'High Nitrogen Soil': {'range': (91, 120), 'color': '#42a5f5'},
        'Excessive Nitrogen Soil (Overfertilized)': {'range': (121, 140), 'color': '#ab47bc'}
    }
    
    descriptions = {
        'Very Poor Nitrogen Soil': 'Extremely deficient in nitrogen; plants appear pale green or yellowish.',
        'Low Nitrogen Soil': 'Low nitrogen levels; yields below optimal.',
        'Moderate Nitrogen Soil (Optimal Range)': 'Ideal nitrogen level for most crops; healthy growth and yield.',
        'High Nitrogen Soil': 'Excess nitrogen; excessive leaf growth, reduced fruiting.',
        'Excessive Nitrogen Soil (Overfertilized)': 'Overfertilized; salt buildup, root inhibition, biological inactivity.'
    }
    
    tips = {
        'Very Poor Nitrogen Soil': 'Apply composted manure or green manure crops; rotate with legumes; avoid overwatering.',
        'Low Nitrogen Soil': 'Use balanced NPK fertilizers; return crop residues; practice mulching.',
        'Moderate Nitrogen Soil (Optimal Range)': 'Maintain through moderate fertilization and crop rotation; test soil regularly.',
        'High Nitrogen Soil': 'Reduce nitrogen fertilizers; add carbon-rich matter; irrigate moderately.',
        'Excessive Nitrogen Soil (Overfertilized)': 'Stop N fertilizers; grow nitrogen-consuming crops; apply compost with high C:N ratio.'
    }
    
    for category, info in categories.items():
        if info['range'][0] <= n_value <= info['range'][1]:
            return category, descriptions[category], tips[category], info['color']
    
    return 'Unknown', 'Value outside expected range', 'Please consult with agricultural expert', '#666666'

# Tampilkan hasil prediksi
if predict_clicked:
    input_data = [air_temp, wind_speed, pressure, k, temp_pressure_interaction, k_n_ratio]
    result = predict(input_data)
    
    # Simpan hasil untuk menghindari rerun
    if 'last_prediction' not in st.session_state:
        st.session_state.last_prediction = result
    
    st.session_state.last_prediction = result
    
    with st.container():
        st.markdown('<div class="result-title">Nitrogen Prediction Result</div>', unsafe_allow_html=True)
        
        # Animasi count-up untuk nilai nitrogen
        placeholder = animate_value(result, duration=1.5)
        
        # Dapatkan kategori dan informasi
        category, description, tips, color = get_nitrogen_category(result)
        
        # Tampilkan kategori dengan styling
        st.markdown(f'''
        <div class="category-card" style="border-left-color: {color}">
            <div class="category-title">{category}</div>
            <div class="category-desc">{description}</div>
            <div class="tips-section">
                <div class="tips-title">Recommendations:</div>
                <div>{tips}</div>
            </div>
        </div>
        ''', unsafe_allow_html=True)

# Footer informatif
st.markdown("""
<div style="text-align: center; margin-top: 3rem; color: #a8d5a8; font-size: 0.9rem;">
    Soil Intelligence Dashboard • Powered by Random Forest • Professional Agricultural Analytics
</div>
""", unsafe_allow_html=True)