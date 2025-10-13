import streamlit as st
from predictor import predict
import time

<<<<<<< HEAD
# Konfigurasi halaman
st.set_page_config(
    page_title="Soil Intelligence Dashboard",
    page_icon="🌱",
    layout="centered"
)
=======
st.title("NitroSense: Soil Nitrogen Prediction using Random Forest")
st.write("A Random Forest machine learning model designed to predict soil nitrogen levels based on various soil characteristics and environmental parameters. This model helps in estimating soil fertility and supporting better agricultural decision-making..")
>>>>>>> f5870553bd1fe2970c91e9df1106659e45b27d8b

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
    
    /* Menghilangkan background color dan styling pada label min dan max slider */
    .stSlider > div > div > div > div > div:first-child,
    .stSlider > div > div > div > div > div:last-child {
        background-color: transparent !important;
        color: #88ccaa !important;
        font-size: 0.8rem !important;
        padding: 0 !important;
        margin: 0 !important;
    }
    
    /* Menghilangkan background pada semua elemen label slider */
    .stSlider label {
        background-color: transparent !important;
    }
    
    /* Styling untuk number input yang lebih fleksibel */
    .stNumberInput > div > div > input {
        background: rgba(255, 255, 255, 0.1) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        color: white !important;
        border-radius: 8px !important;
    }
    
    /* Menghilangkan background dari container slider */
    .stSlider > div > div {
        background-color: transparent !important;
    }
    
    /* Target spesifik untuk angka min dan max slider */
    div[data-testid="stSlider"] > div > div > div > div:first-child,
    div[data-testid="stSlider"] > div > div > div > div:last-child {
        background: transparent !important;
        background-color: transparent !important;
    }
    
    /* Memastikan teks slider transparan */
    .stSlider > div > div > div > div > div {
        background: transparent !important;
        background-color: transparent !important;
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
if 'air_temp' not in st.session_state:
    for key in slider_configs:
        st.session_state[key] = slider_configs[key]['default']

# Membuat slider dan input number untuk setiap parameter
values = {}
for key, config in slider_configs.items():
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Slider dengan batas maksimal
        slider_value = st.slider(
            config['label'],
            min_value=config['min'],
            max_value=config['max'],
            value=st.session_state[key],
            step=config['step'],
            key=f"{key}_slider"
        )
        values[key] = slider_value
    
    with col2:
        # Input number tanpa batas maksimal (hanya untuk display)
        manual_input = st.number_input(
            f"{config['label']} Value",
            min_value=None,  # Tidak ada batas minimal
            max_value=None,  # Tidak ada batas maksimal
            value=slider_value,  # Tetap menggunakan nilai dari slider
            step=config['step'],
            key=f"{key}_input",
            label_visibility="collapsed"
        )
        
        # Jika input manual berbeda dengan slider value, update session state
        # Tapi slider tetap akan membatasi nilai pada batas maksimalnya
        if manual_input != slider_value:
            # Untuk slider, kita tetap batasi pada nilai maksimal
            clamped_value = min(max(manual_input, config['min']), config['max'])
            st.session_state[key] = clamped_value
            st.rerun()

# Hitung interaksi
temp_pressure_interaction = values['air_temp'] * values['pressure']
k_n_ratio = values['k'] / (values['air_temp'] + 1e-5)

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

# Section hasil prediksi
if predict_clicked:
    # Scroll ke hasil prediksi dengan animasi yang lebih smooth
    st.markdown("""
    <script>
        function scrollToResults() {
            const resultsSection = document.querySelector('[data-testid="stVerticalBlock"]');
            if (resultsSection) {
                const elements = resultsSection.querySelectorAll('*');
                let targetElement = null;
                
                // Cari elemen yang berisi hasil prediksi
                for (let element of elements) {
                    if (element.textContent && element.textContent.includes('Soil Analysis Results')) {
                        targetElement = element;
                        break;
                    }
                }
                
                if (targetElement) {
                    targetElement.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                } else {
                    // Fallback: scroll ke bawah
                    window.scrollTo({
                        top: document.body.scrollHeight,
                        behavior: 'smooth'
                    });
                }
            }
        }
        
        // Tunggu sebentar untuk memastikan konten sudah ter-render
        setTimeout(scrollToResults, 500);
    </script>
    """, unsafe_allow_html=True)
    
    # Gunakan nilai aktual dari input (bukan nilai clamped) untuk prediksi
    actual_values = {
        'air_temp': st.session_state.get(f"air_temp_input", values['air_temp']),
        'wind_speed': st.session_state.get(f"wind_speed_input", values['wind_speed']),
        'pressure': st.session_state.get(f"pressure_input", values['pressure']),
        'k': st.session_state.get(f"k_input", values['k'])
    }
    
    # Hitung ulang interaksi dengan nilai aktual
    temp_pressure_interaction_actual = actual_values['air_temp'] * actual_values['pressure']
    k_n_ratio_actual = actual_values['k'] / (actual_values['air_temp'] + 1e-5)
    
    input_data = [
        actual_values['air_temp'], 
        actual_values['wind_speed'], 
        actual_values['pressure'], 
        actual_values['k'], 
        temp_pressure_interaction_actual, 
        k_n_ratio_actual
    ]
    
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

# Footer informatif
st.markdown("""
<div style="text-align: center; margin-top: 3rem; color: #88ccaa; font-size: 0.9rem;">
    <hr style="border: 0.5px solid rgba(255, 255, 255, 0.1); margin: 2rem 0;">
    Soil Intelligence Dashboard • Powered by Machine Learning • Optimize Your Agriculture
</div>
""", unsafe_allow_html=True)