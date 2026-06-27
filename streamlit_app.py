import streamlit as st
import pickle
import numpy as np
import pandas as pd

# ---------------------
# Page Config
# ---------------------
st.set_page_config(
    page_title="Laptop Price Predictor",
    page_icon="💻",
    layout="centered"
)

# ---------------------
# Load Model & Data
# ---------------------
import os

base_path = os.path.dirname(__file__)
pipe = pickle.load(open(os.path.join(base_path, 'pipe.pkl'), 'rb'))
df = pickle.load(open(os.path.join(base_path, 'df.pkl'), 'rb'))

# ---------------------
# Title
# ---------------------
st.title("💻 Laptop Price Predictor")
st.markdown("Select your desired laptop configuration and get an estimated price instantly.")
st.markdown("---")

# ---------------------
# Input Fields — 2 columns layout
# ---------------------
col1, col2 = st.columns(2)

with col1:
    company = st.selectbox('Brand', df['Company'].unique())

with col2:
    type = st.selectbox('Type', df['TypeName'].unique())

col3, col4 = st.columns(2)

with col3:
    ram = st.selectbox('RAM (in GB)', [2, 4, 6, 8, 12, 16, 24, 32, 64])

with col4:
    weight = st.number_input('Weight of the Laptop (in kg)', min_value=0.5, max_value=5.0, value=1.5, step=0.1)

col5, col6 = st.columns(2)

with col5:
    touchscreen = st.selectbox('Touchscreen', ['No', 'Yes'])

with col6:
    ips = st.selectbox('IPS Display', ['No', 'Yes'])

col7, col8 = st.columns(2)

with col7:
    screen_size = st.slider('Screen Size (in inches)', 10.0, 18.0, 13.0)

with col8:
    resolution = st.selectbox('Screen Resolution', [
        '1920x1080', '1366x768', '1600x900',
        '3840x2160', '3200x1800', '2880x1800',
        '2560x1600', '2560x1440', '2304x1440'
    ])

col9, col10 = st.columns(2)

with col9:
    cpu = st.selectbox('CPU Brand', df['Cpu brand'].unique())

with col10:
    gpu = st.selectbox('GPU Brand', df['Gpu brand'].unique())

col11, col12 = st.columns(2)

with col11:
    hdd = st.selectbox('HDD (in GB)', [0, 128, 256, 512, 1024, 2048])

with col12:
    ssd = st.selectbox('SSD (in GB)', [0, 8, 128, 256, 512, 1024])

os = st.selectbox('Operating System', df['os'].unique())

st.markdown("---")

# ---------------------
# Predict Button
# ---------------------
if st.button('🔍 Predict Price', use_container_width=True):

    # Encode yes/no
    touchscreen_val = 1 if touchscreen == 'Yes' else 0
    ips_val = 1 if ips == 'Yes' else 0

    # Calculate PPI
    X_res = int(resolution.split('x')[0])
    Y_res = int(resolution.split('x')[1])
    ppi = ((X_res**2) + (Y_res**2))**0.5 / screen_size

    # DataFrame banao — same column order jaise notebook mein X_train tha
    query = pd.DataFrame([[
        company, type, int(ram), float(weight),
        touchscreen_val, ips_val, float(ppi),
        cpu, int(hdd), int(ssd), gpu, os
    ]], columns=[
        'Company', 'TypeName', 'Ram', 'Weight',
        'Touchscreen', 'Ips', 'ppi',
        'Cpu brand', 'HDD', 'SSD', 'Gpu brand', 'os'
    ])

    # Predict
    predicted_price = int(np.exp(pipe.predict(query)[0]))

    st.success(f"### 💰 Estimated Price: ₹ {predicted_price:,}")
    st.caption("Note: This is an estimated price based on the trained model. Actual market prices may vary.")