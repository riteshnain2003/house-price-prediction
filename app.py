import streamlit as st
import joblib
import pandas as pd

# Load pipeline and model
pipeline = joblib.load("pipeline.pkl")
model = joblib.load("model.pkl")

# Page config
st.set_page_config(page_title="🏡 Housing Price Predictor", page_icon="🏠", layout="centered")

# Custom CSS
st.markdown("""
    <style>
        .main {
            background-color: #f5f7fa;
            padding: 20px;
        }
        .title {
            text-align: center;
            color: #2c3e50;
            font-size: 40px;
            font-weight: bold;
        }
        .subtitle {
            text-align: center;
            color: #7f8c8d;
            font-size: 18px;
            margin-bottom: 30px;
        }
        .stButton>button {
            background-color: #3498db;
            color: white;
            font-size: 18px;
            padding: 10px 20px;
            border-radius: 10px;
            border: none;
        }
        .stButton>button:hover {
            background-color: #2980b9;
        }
        .prediction-box {
            background: white;
            padding: 20px;
            border-radius: 15px;
            text-align: center;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
        }
        .prediction-text {
            font-size: 24px;
            color: #27ae60;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("<h1 class='title'>🏡 Housing Price Prediction</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Fill in the details below and get an estimated house price instantly!</p>", unsafe_allow_html=True)

# Sidebar for instructions
st.sidebar.header("ℹ️ Instructions")
st.sidebar.write("""
- Enter housing details in the form.
- Click **Predict** to estimate the price.
- Model trained on California Housing dataset.
""")

# Input Form
st.subheader("📍 Location Details")
col1, col2 = st.columns(2)
with col1:
    longitude = st.number_input("Longitude", -180.0, 180.0, -120.0)
with col2:
    latitude = st.number_input("Latitude", -90.0, 90.0, 35.0)

st.subheader("🏘 Housing & Demographics")
col3, col4 = st.columns(2)
with col3:
    housing_median_age = st.number_input("Housing Median Age", 1, 100, 20)
    total_rooms = st.number_input("Total Rooms", 1, 50000, 2000)
    total_bedrooms = st.number_input("Total Bedrooms", 1, 10000, 400)
with col4:
    population = st.number_input("Population", 1, 50000, 1000)
    households = st.number_input("Households", 1, 10000, 300)
    median_income = st.number_input("Median Income", 0.0, 20.0, 3.0)

st.subheader("🌊 Proximity to Ocean")
ocean_proximity = st.selectbox("Ocean Proximity", ["<1H OCEAN", "INLAND", "NEAR BAY", "NEAR OCEAN", "ISLAND"])

# Prediction
if st.button("🔮 Predict Price"):
    input_data = pd.DataFrame([{
        "longitude": longitude,
        "latitude": latitude,
        "housing_median_age": housing_median_age,
        "total_rooms": total_rooms,
        "total_bedrooms": total_bedrooms,
        "population": population,
        "households": households,
        "median_income": median_income,
        "ocean_proximity": ocean_proximity
    }])

    processed_data = pipeline.transform(input_data)
    prediction = model.predict(processed_data)

    st.markdown(f"""
        <div class='prediction-box'>
            <p class='prediction-text'>🏠 Predicted House Price: <br> <span style='font-size:28px;'>${prediction[0]:,.2f}</span></p>
        </div>
    """, unsafe_allow_html=True)
