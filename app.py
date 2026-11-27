import streamlit as st
import pandas as pd
import pickle

# Load the saved model pipeline
with open('diamond_price_pipeline.pkl', 'rb') as file:
    pipeline = pickle.load(file)

st.set_page_config(page_title="Diamond Price Predictor", page_icon="💎")
st.title("💎 Diamond Price Prediction App")
st.write("Enter the diamond characteristics below to predict its estimated price.")

col1, col2 = st.columns(2)

with col1:
    carat = st.number_input("Carat", min_value=0.1, max_value=5.5, value=0.70, step=0.01)
    cut = st.selectbox("Cut", ['Ideal', 'Premium', 'Very Good', 'Good', 'Fair'])
    color = st.selectbox("Color (D = Best, J = Worst)", ['D', 'E', 'F', 'G', 'H', 'I', 'J'])
    clarity = st.selectbox("Clarity", ['IF', 'VVS1', 'VVS2', 'VS1', 'VS2', 'SI1', 'SI2', 'I1'])

with col2:
    depth = st.number_input("Depth (%)", min_value=40.0, max_value=80.0, value=61.5, step=0.1)
    table = st.number_input("Table (%)", min_value=40.0, max_value=95.0, value=57.0, step=0.1)
    x = st.number_input("Length - x (mm)", min_value=0.1, max_value=12.0, value=5.70, step=0.01)
    y = st.number_input("Width - y (mm)", min_value=0.1, max_value=12.0, value=5.72, step=0.01)
    z = st.number_input("Depth - z (mm)", min_value=0.1, max_value=12.0, value=3.52, step=0.01)

if st.button("Predict Price 💰", type="primary"):
    input_data = pd.DataFrame({
        'carat': [carat],
        'cut': [cut],
        'color': [color],
        'clarity': [clarity],
        'depth': [depth],
        'table': [table],
        'x': [x],
        'y': [y],
        'z': [z]
    })
    
    prediction = pipeline.predict(input_data)[0]
    st.success(f"### Estimated Diamond Price: **${prediction:,.2f}**")