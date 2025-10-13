import streamlit as st
import time
from predictor import predict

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
        background: linear-gradient(135deg, #0c2b26 0%, #1a3d34 50%, #2d5c4f 100%);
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
        color: #a8d5ba;
        font-weight: 300;
        letter-spacing: 1px;
    }
    
    .input-section {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        margin: 2rem 0;
        border: 1px solid rgba(0, 255, 136, 0.2);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    
    .slider-container {
        margin-bottom: 1.5rem;
    }
    
    .slider-label {
        color: #e0f7e9;
        font-weight: 600;
        margin-bottom: 0.5rem;
        display: block;
    }
    
    .input-row {
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    
    .slider-col {
        flex: 1;
    }
    
    .input-col {
        width: 120px;
    }
    
    .stSlider > div > div > div {
        background: linear-gradient(90deg, #00ff88 0%, #00ccff 100%);
    }
    
    .predict-button {
        background: linear-gradient(45deg, #00ff88, #00ccff);
        border: none;
        color: #0c2b26;
        font-weight: 600;
        padding: 0.75rem 2rem;
        border-radius: 50px;
        font-size: 1.1rem;
        margin: 1rem 0;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    .predict-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0, 255, 136, 0.4);
    }
    
    .result-section {
        background: rgba(255, 255, 255, 0.08);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        margin: 2rem 0;
        border: 1px solid rgba(0, 255, 136, 0.3);
        animation: slideUp 0.8s ease-out;
    }
    
    @keyframes slideUp {
        0% { opacity: 0; transform: translateY(30px); }
        100% { opacity: 1; transform: translateY(0); }
    }
    
    .nitrogen-value {
        font-size: 4rem;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(45deg, #00ff88, #00ccff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 1rem 0;
    }
    
    .category-card {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 4px solid #00ff88;
    }
    
    .category-title {
        color: #00ff88;
        font-weight: 600;
        font-size: 1.3rem;
        margin-bottom: 0.5rem;
    }
    
    .progress-bar {
        height: 8px;
        background: rgba(255, 255, 255, 0.2);
        border-radius: 10px;
        margin: 1rem 0;
        overflow: hidden;
    }
    
    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #ff6b6b, #ffa500, #00ff88, #00ccff);
        border-radius: 10px;
        transition: width 2s ease-in-out;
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

# Konfigurasi slider
slider_configs = {
    'air_temp': {'min': 13.89, 'max': 38.02, 'label': '🌡️ Air Temperature (C)', 'step': 0.1},
    'wind_speed': {'min': 1.41, 'max': 19.85, 'label': '💨 Wind Speed (Km/h)', 'step': 0.1},
    'pressure': {'min': 101.00, 'max': 101.86, 'label': '📊 Pressure (KPa)', 'step': 0.01},
    'k': {'min': 5.00, 'max': 85.00, 'label': '🧪 K Value', 'step': 0.1}
}

# Input variables dengan slider dan input manual
values = {}
for key, config in slider_configs.items():
    st.markdown(f'<div class="slider-container">', unsafe_allow_html=True)
    st.markdown(f'<span class="slider-label">{config["label"]}</span>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        slider_value = st.slider(
            "",
            min_value=float(config['min']),
            max_value=float(config['max']),
            value=float((config['min'] + config['max']) / 2),
            step=config['step'],
            key=f"{key}_slider",
            label_visibility="collapsed"
        )
    
    with col2:
        manual_value = st.number_input(
            "",
            min_value=float(config['min']),
            max_value=float(config['max']),
            value=slider_value,
            step=config['step'],
            key=f"{key}_input",
            label_visibility="collapsed"
        )
    
    # Sync slider dan input manual
    values[key] = manual_value
    if manual_value != slider_value:
        st.session_state[f"{key}_slider"] = manual_value
    
    st.markdown('</div>', unsafe_allow_html=True)

# Hitung variabel interaksi
temp_pressure_interaction = values['air_temp'] * values['pressure']
k_n_ratio = values['k'] / (values['air_temp'] + 1e-5)

# Tombol predict dengan styling khusus
predict_clicked = st.button(
    '🧠 PREDICT NITROGEN LEVEL',
    use_container_width=True,
    type="primary"
)

st.markdown('</div>', unsafe_allow_html=True)

# Fungsi animasi count-up
def animate_count_up(target_value, duration=2.0):
    progress_bar = st.empty()
    value_display = st.empty()
    
    start_value = 0
    end_value = target_value
    steps = 60
    step_duration = duration / steps
    
    progress_container = st.empty()
    
    for i in range(steps + 1):
        current_value = start_value + (end_value - start_value) * (i / steps)
        
        # Progress bar
        progress_percentage = min(current_value / 140.0, 1.0)  # Normalize to 140 max
        progress_html = f"""
        <div class="progress-bar">
            <div class="progress-fill" style="width: {progress_percentage * 100}%"></div>
        </div>
        """
        progress_container.markdown(progress_html, unsafe_allow_html=True)
        
        # Value display
        value_display.markdown(
            f'<div class="nitrogen-value">{current_value:.1f}</div>',
            unsafe_allow_html=True
        )
        
        time.sleep(step_duration)
    
    return end_value

# Kategori kesuburan tanah
fertility_categories = {
    "Very Poor Nitrogen Soil": {
        "range": "0 – 20",
        "description": "Extremely deficient in nitrogen; plants appear pale green or yellowish.",
        "tips": "Apply composted manure or green manure crops; rotate with legumes; avoid overwatering.",
        "color": "#ff6b6b"
    },
    "Low Nitrogen Soil": {
        "range": "21 – 50", 
        "description": "Low nitrogen levels; yields below optimal.",
        "tips": "Use balanced NPK fertilizers; return crop residues; practice mulching.",
        "color": "#ffa500"
    },
    "Moderate Nitrogen Soil (Optimal Range)": {
        "range": "51 – 90",
        "description": "Ideal nitrogen level for most crops; healthy growth and yield.",
        "tips": "Maintain through moderate fertilization and crop rotation; test soil regularly.", 
        "color": "#00ff88"
    },
    "High Nitrogen Soil": {
        "range": "91 – 120",
        "description": "Excess nitrogen; excessive leaf growth, reduced fruiting.",
        "tips": "Reduce nitrogen fertilizers; add carbon-rich matter; irrigate moderately.",
        "color": "#00ccff"
    },
    "Excessive Nitrogen Soil (Overfertilized)": {
        "range": "121 – 140+",
        "description": "Overfertilized; salt buildup, root inhibition, biological inactivity.",
        "tips": "Stop N fertilizers; grow nitrogen-consuming crops; apply compost with high C:N ratio.",
        "color": "#ff00ff"
    }
}

# Handle prediksi
if predict_clicked:
    input_data = [
        values['air_temp'], 
        values['wind_speed'], 
        values['pressure'], 
        values['k'],
        temp_pressure_interaction, 
        k_n_ratio
    ]
    
    result = predict(input_data)
    
    # Section hasil prediksi
    st.markdown('<div class="result-section">', unsafe_allow_html=True)
    
    st.markdown('<div style="text-align: center; color: #e0f7e9; font-size: 1.5rem; margin-bottom: 1rem;">🎯 PREDICTION RESULT</div>', unsafe_allow_html=True)
    
    # Animasi count-up
    final_value = animate_count_up(result, duration=2.0)
    
    # Tentukan kategori
    category = None
    if result <= 20:
        category = "Very Poor Nitrogen Soil"
    elif result <= 50:
        category = "Low Nitrogen Soil"
    elif result <= 90:
        category = "Moderate Nitrogen Soil (Optimal Range)"
    elif result <= 120:
        category = "High Nitrogen Soil"
    else:
        category = "Excessive Nitrogen Soil (Overfertilized)"
    
    # Tampilkan kategori
    category_info = fertility_categories[category]
    
    st.markdown(f"""
    <div class="category-card">
        <div class="category-title">{category}</div>
        <div style="color: #b8e6cf; margin-bottom: 0.5rem;">
            <strong>Range:</strong> {category_info['range']} N
        </div>
        <div style="color: #c8f0dc; margin-bottom: 1rem;">
            {category_info['description']}
        </div>
        <div style="color: #d4f7e4;">
            <strong>💡 Recommendations:</strong> {category_info['tips']}
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("""
<div style="text-align: center; color: #88c9a8; margin-top: 3rem; padding: 1rem;">
    <hr style="border: none; height: 1px; background: linear-gradient(90deg, transparent, #00ff88, transparent); margin: 2rem 0;">
    Soil Intelligence Dashboard v1.0 • Powered by AI & Environmental Science
</div>
""", unsafe_allow_html=True)