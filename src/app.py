import streamlit as st
import joblib
import pandas as pd

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Heating Load Prediction",
    page_icon="🏠",
    layout="wide"
)

# -----------------------------
# Custom Styling
# -----------------------------
st.markdown("""
<style>

.main {
    background-color: #f8f9fa;
}

.stButton > button {
    background-color: #0066cc;
    color: white;
    border-radius: 10px;
    height: 50px;
    width: 100%;
    font-size: 18px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #004c99;
    color: white;
}

.prediction-box {
    padding: 20px;
    border-radius: 12px;
    background-color: #d4edda;
    border: 2px solid #28a745;
    text-align: center;
    font-size: 30px;
    font-weight: bold;
    color: #155724;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load("notebooks/linear_regression_model.pkl")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("📊 Project Information")

st.sidebar.info("""
**Project:** Heating Load Prediction

**Algorithm Used:** Linear Regression

**R² Score:** 0.916

**Developed Using:**
- Python
- Pandas
- Scikit-Learn
- Streamlit
""")

# -----------------------------
# Main Title
# -----------------------------
st.title("🏠 Heating Load Prediction System")

st.markdown("""
Predict the **Heating Load** of a building based on its physical and architectural characteristics.
""")

st.markdown("---")

# -----------------------------
# Input Fields
# -----------------------------
col1, col2 = st.columns(2)

with col1:

    relative_compactness = st.number_input(
        "Relative Compactness",
        min_value=0.0,
        value=0.62
    )

    wall_area = st.number_input(
        "Wall Area",
        min_value=0.0,
        value=300.0
    )

    overall_height = st.number_input(
        "Overall Height",
        min_value=0.0,
        value=3.5
    )

    glazing_area = st.number_input(
        "Glazing Area",
        min_value=0.0,
        value=0.25
    )

with col2:

    surface_area = st.number_input(
        "Surface Area",
        min_value=0.0,
        value=700.0
    )

    roof_area = st.number_input(
        "Roof Area",
        min_value=0.0,
        value=220.5
    )

    orientation = st.selectbox(
        "Orientation",
        [2, 3, 4, 5]
    )

    glazing_area_distribution = st.selectbox(
        "Glazing Area Distribution",
        [0, 1, 2, 3, 4, 5]
    )

# -----------------------------
# Prediction Button
# -----------------------------
if st.button("🔍 Predict Heating Load"):

    input_data = pd.DataFrame(
        [[
            relative_compactness,
            surface_area,
            wall_area,
            roof_area,
            overall_height,
            orientation,
            glazing_area,
            glazing_area_distribution
        ]],
        columns=[
            'Relative_Compactness',
            'Surface_Area',
            'Wall_Area',
            'Roof_Area',
            'Overall_Height',
            'Orientation',
            'Glazing_Area',
            'Glazing_Area_Distribution'
        ]
    )

    prediction = model.predict(input_data)

    st.markdown("## ✅ Prediction Result")

    st.markdown(
        f"""
        <div class='prediction-box'>
            Predicted Heating Load<br>
            {prediction[0]:.2f}
        </div>
        """,
        unsafe_allow_html=True
    )

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")

st.caption(
    "Developed using Python, Scikit-Learn, Pandas and Streamlit"
)