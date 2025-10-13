import streamlit as st
from predictor import predict
import time

# Konfigurasi halaman
st.set_page_config(
    page_title="Soil Intelligence Dashboard",
    page_icon="🌱",
    layout="centered"
)

# CSS inline untuk styling modern
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    .main {
        background: linear-gradient(135deg, #0c1f14 0%, #1a3c2b 100%);
        font-family: 'Inter', sans-serif;
    }
    
    .title-container {
        text-align: center;
        padding: 2rem 0;
        animation: fadeInScale 1.5s ease-out;
    }
    
    @keyframes fadeInScale {
        0% { opacity: 0; transform: scale(0.8); }
        100% { opacity: 1; transform: scale(1); }
    }
    
    .main-title {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(45deg, #00ff88, #00ccff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
    }
    
    .subtitle {
        font-size: 1.2rem;
        color: #88ccaa;
        font-weight: 300;
        letter-spacing: 1px;
    }
    
    .predict-btn-container {
        display: flex;
        justify-content: center;
        margin: 2rem 0;
    }
    
    @keyframes slideInUp {
        0% { opacity: 0; transform: translateY(20px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    .nitrogen-value {
        font-size: 3rem;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(45deg, #00ff88, #00ccff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 1rem 0;
    }
    
    .soil-bar-container {
        background: rgba(255, 255, 255, 0.1);
        height: 40px;
        border-radius: 20px;
        margin: 2rem 0;
        position: relative;
        overflow: hidden;
    }
    
    .soil-bar-fill {
        height: 100%;
        border-radius: 20px;
        background: linear-gradient(90deg, #8B4513 0%, #CD853F 50%, #00ff88 100%);
        transition: width 2s ease-in-out;
        position: relative;
    }
    
    .bar-labels {
        display: flex;
        justify-content: space-between;
        margin-top: 0.5rem;
        color: #88ccaa;
        font-size: 0.9rem;
    }
    
    .category-card {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 4px solid;
        animation: fadeIn 1s ease-out;
    }
    
    @keyframes fadeIn {
        0% { opacity: 0; }
        100% { opacity: 1; }
    }
    
    .very-poor { border-left-color: #8B4513; }
    .low { border-left-color: #CD853F; }
    .moderate { border-left-color: #32CD32; }
    .high { border-left-color: #228B22; }
    .excessive { border-left-color: #006400; }
    
    .category-title {
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    .tips-section {
        background: rgba(139, 69, 19, 0.1);
        border-radius: 10px;
        padding: 1rem;
        margin-top: 1rem;
        border-left: 4px solid #32CD32;
    }
    
    /* Styling untuk slider dengan gradasi coklat ke hijau */
    .stSlider > div > div > div {
        background: linear-gradient(90deg, #8B4513 0%, #CD853F 25%, #32CD32 50%, #228B22 75%, #006400 100%) !important;
    }
    
    .stSlider > div > div > div > div {
        background-color: #ffffff !important;
    }
    
    /* Menghilangkan background color pada label min dan max slider */
    .stSlider > div > div > div > div > div:first-child,
    .stSlider > div > div > div > div > div:last-child {
        background-color: transparent !important;
        color: #88ccaa !important;
        font-size: 0.8rem !important;
    }
    
    /* Styling untuk number input */
    .stNumberInput > div > div > input {
        background: rgba(255, 255, 255, 0.1) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        color: white !important;
        border-radius: 8px !important;
    }
    
    /* Tombol predict styling */
    .stButton > button {
        background: linear-gradient(45deg, #8B4513, #32CD32) !important;
        border: none !important;
        color: white !important;
        padding: 12px 40px !important;
        border-radius: 25px !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
        width: auto !important;
        min-width: 250px !important;
        box-shadow: 0 4px 15px rgba(50, 205, 50, 0.3) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(50, 205, 50, 0.4) !important;
        background: linear-gradient(45deg, #CD853F, #228B22) !important;
    }
</style>
""", unsafe_allow_html=True)

# Header dengan animasi
st.markdown("""
<div class="title-container">
    <div class="main-title">Soil Intelligence Dashboard</div>
    <div class="subtitle">Smart Nitrogen Prediction Powered by Random Forest</div>
</div>
""", unsafe_allow_html=True)

# Section input dengan styling modern
st.markdown('<div class="input-section">', unsafe_allow_html=True)
st.markdown("### 🌡️ Soil & Environmental Parameters")

# Konfigurasi slider dengan nilai default
slider_configs = {
    'air_temp': {'min': 13.89, 'max': 38.02, 'label': 'Air Temperature (°C)', 'step': 0.1, 'default': 25.0},
    'wind_speed': {'min': 1.41, 'max': 19.85, 'label': 'Wind Speed (Km/h)', 'step': 0.1, 'default': 10.0},
    'pressure': {'min': 101.00, 'max': 101.86, 'label': 'Pressure (KPa)', 'step': 0.01, 'default': 101.0},
    'k': {'min': 5.00, 'max': 85.00, 'label': 'Potassium (K)', 'step': 0.1, 'default': 5.0}
}

# Inisialisasi session state untuk nilai input
if 'input_values' not in st.session_state:
    st.session_state.input_values = {}
    for key in slider_configs:
        st.session_state.input_values[key] = slider_configs[key]['default']

# Membuat slider dan input number untuk setiap parameter
current_values = {}
for key, config in slider_configs.items():
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Slider dengan batas maksimal
        slider_value = st.slider(
            config['label'],
            min_value=config['min'],
            max_value=config['max'],
            value=st.session_state.input_values[key],
            step=config['step'],
            key=f"{key}_slider"
        )
        current_values[key] = slider_value
    
    with col2:
        # Input number tanpa batas maksimal
        manual_input = st.number_input(
            f"{config['label']} Value",
            min_value=None,
            max_value=None,
            value=current_values[key],
            step=config['step'],
            key=f"{key}_input",
            label_visibility="collapsed"
        )
        
        # Update nilai jika input manual berubah
        if manual_input != current_values[key]:
            # Untuk slider, kita tetap batasi pada nilai maksimal
            clamped_value = min(max(manual_input, config['min']), config['max'])
            current_values[key] = manual_input  # Simpan nilai asli untuk prediksi
            st.session_state.input_values[key] = clamped_value  # Untuk slider
            st.rerun()
        else:
            current_values[key] = slider_value

# Update session state dengan nilai current
for key in current_values:
    st.session_state.input_values[key] = current_values[key]

# Hitung interaksi menggunakan nilai current (bukan clamped)
temp_pressure_interaction = current_values['air_temp'] * current_values['pressure']
k_n_ratio = current_values['k'] / (current_values['air_temp'] + 1e-5)

st.markdown('</div>', unsafe_allow_html=True)

# Tombol predict dengan styling yang diperbaiki
st.markdown("""
<style>
    .stButton > button {
        background: linear-gradient(45deg, #8B4513, #32CD32) !important;
        border: none !important;
        color: white !important;
        padding: 12px 40px !important;
        border-radius: 25px !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
        width: auto !important;
        min-width: 250px !important;
        box-shadow: 0 4px 15px rgba(50, 205, 50, 0.3) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(50, 205, 50, 0.4) !important;
        background: linear-gradient(45deg, #CD853F, #228B22) !important;
    }
</style>
""", unsafe_allow_html=True)

# Container untuk tombol yang terpusat
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    predict_clicked = st.button('🌱 Predict Nitrogen Soil Level')

# Section hasil prediksi - SIMPLE VERSION tanpa session state kompleks
if predict_clicked:
    # Scroll ke hasil prediksi
    st.markdown("""
    <script>
        setTimeout(function() {
            window.scrollTo({
                top: document.body.scrollHeight,
                behavior: 'smooth'
            });
        }, 100);
    </script>
    """, unsafe_allow_html=True)
    
    # Gunakan nilai current untuk prediksi
    input_data = [
        current_values['air_temp'], 
        current_values['wind_speed'], 
        current_values['pressure'], 
        current_values['k'], 
        temp_pressure_interaction, 
        k_n_ratio
    ]
    
    # Tampilkan debug info (opsional)
    with st.expander("Debug Info"):
        st.write("Input values:", current_values)
        st.write("Input data for prediction:", input_data)
    
    try:
        result = predict(input_data)
        
        # Normalisasi hasil untuk progress bar (0-140)
        progress_percentage = min(result / 140.0, 1.0)
        
        # Tentukan kategori tanah dengan informasi lengkap
        if result <= 20:
            category = "Very Poor Nitrogen Soil"
            category_class = "very-poor"
            description = "Extremely deficient in nitrogen; plants appear pale green or yellowish."
            tips = "Apply composted manure or green manure crops; rotate with legumes; avoid overwatering."
            nitrogen_range = "0 – 20"
        elif result <= 50:
            category = "Low Nitrogen Soil"
            category_class = "low"
            description = "Low nitrogen levels; yields below optimal."
            tips = "Use balanced NPK fertilizers; return crop residues; practice mulching."
            nitrogen_range = "21 – 50"
        elif result <= 90:
            category = "Moderate Nitrogen Soil (Optimal Range)"
            category_class = "moderate"
            description = "Ideal nitrogen level for most crops; healthy growth and yield."
            tips = "Maintain through moderate fertilization and crop rotation; test soil regularly."
            nitrogen_range = "51 – 90"
        elif result <= 120:
            category = "High Nitrogen Soil"
            category_class = "high"
            description = "Excess nitrogen; excessive leaf growth, reduced fruiting."
            tips = "Reduce nitrogen fertilizers; add carbon-rich matter; irrigate moderately."
            nitrogen_range = "91 – 120"
        else:
            category = "Excessive Nitrogen Soil (Overfertilized)"
            category_class = "excessive"
            description = "Overfertilized; salt buildup, root inhibition, biological inactivity."
            tips = "Stop N fertilizers; grow nitrogen-consuming crops; apply compost with high C:N ratio."
            nitrogen_range = "121 – 140+"
        
        # Tampilkan hasil dengan animasi
        st.markdown("### 📊 Soil Analysis Results")
        
        # Animasi count-up untuk nilai nitrogen
        placeholder = st.empty()
        for i in range(0, int(result) + 1, max(1, int(result / 50))):
            placeholder.markdown(f'<div class="nitrogen-value">{i:.1f} N</div>', unsafe_allow_html=True)
            time.sleep(0.03)
        
        # Progress bar animasi
        st.markdown("### Soil Nitrogen Level")
        bar_placeholder = st.empty()
        
        # Animasikan progress bar
        for i in range(0, 101, 2):
            current_progress = progress_percentage * (i / 100.0)
            bar_html = f"""
            <div class="soil-bar-container">
                <div class="soil-bar-fill" style="width: {current_progress * 100:.1f}%;"></div>
            </div>
            <div class="bar-labels">
                <span>0 (Min)</span>
                <span>140 (Max)</span>
            </div>
            """
            bar_placeholder.markdown(bar_html, unsafe_allow_html=True)
            time.sleep(0.02)
        
        # Tampilkan kategori dan rekomendasi dengan informasi lengkap
        st.markdown(f"""
        <div class="category-card {category_class}">
            <div class="category-title">{category}</div>
            <div><strong>Nitrogen Range:</strong> {nitrogen_range}</div>
            <div><strong>Description:</strong> {description}</div>
            <div class="tips-section">
                <strong>🌿 Tips & Recommendations:</strong><br>
                {tips}
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    except Exception as e:
        st.error(f"Error dalam melakukan prediksi: {str(e)}")
        st.info("Pastikan model dan dependencies sudah terinstall dengan benar.")

# Footer informatif
st.markdown("""
<div style="text-align: center; margin-top: 3rem; color: #88ccaa; font-size: 0.9rem;">
    <hr style="border: 0.5px solid rgba(255, 255, 255, 0.1); margin: 2rem 0;">
    Soil Intelligence Dashboard • Powered by Machine Learning • Optimize Your Agriculture
</div>
""", unsafe_allow_html=True)