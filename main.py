import streamlit as st
import pandas as pd
import numpy as np
import joblib

def format_indian_price(price):
    if price >= 10000000:
        return f"₹ {price/10000000:.2f} Crores"
    elif price >= 100000:
        return f"₹ {price/100000:.2f} Lakhs"
    else:
        return f"₹ {price:,.0f}"
    

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load("house_price_prediction_model.pkl")

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 House Price Prediction")
st.write("Fill in the house details to estimate the price.")

st.divider()

# -----------------------------
# User Inputs
# -----------------------------

area = st.number_input(
    "Area (sq.ft)",
    min_value=500,
    max_value=20000,
    value=3000
)

bedrooms = st.selectbox(
    "Bedrooms",
    [1,2,3,4,5,6]
)

bathrooms = st.selectbox(
    "Bathrooms",
    [1,2,3,4,5]
)

stories = st.selectbox(
    "Stories",
    [1,2,3,4]
)

mainroad = st.selectbox(
    "Main Road",
    ["Yes","No"]
)

guestroom = st.selectbox(
    "Guest Room",
    ["Yes","No"]
)

basement = st.selectbox(
    "Basement",
    ["Yes","No"]
)

airconditioning = st.selectbox(
    "Air Conditioning",
    ["Yes","No"]
)

parking = st.selectbox(
    "Parking Spaces",
    [0,1,2,3]
)

prefarea = st.selectbox(
    "Preferred Area",
    ["Yes","No"]
)

furnishing = st.selectbox(
    "Furnishing Status",
    [
        "Furnished",
        "Semi-Furnished",
        "Unfurnished"
    ]
)

# -----------------------------
# Encoding
# -----------------------------

mainroad = 1 if mainroad=="Yes" else 0
guestroom = 1 if guestroom=="Yes" else 0
basement = 1 if basement=="Yes" else 0
airconditioning = 1 if airconditioning=="Yes" else 0
prefarea = 1 if prefarea=="Yes" else 0

semi_furnished = 0
unfurnished = 0

if furnishing=="Semi-Furnished":
    semi_furnished = 1

elif furnishing=="Unfurnished":
    unfurnished = 1

# -----------------------------
# Prediction
# -----------------------------

if st.button("Predict Price"):

    input_df = pd.DataFrame({

        "bedrooms":[bedrooms],
        "bathrooms":[bathrooms],
        "stories":[stories],
        "mainroad":[mainroad],
        "guestroom":[guestroom],
        "basement":[basement],
        "airconditioning":[airconditioning],
        "parking":[parking],
        "prefarea":[prefarea],
        "furnishingstatus_semi-furnished":[semi_furnished],
        "furnishingstatus_unfurnished":[unfurnished],
        "log_area":[np.log1p(area)]
    })

    prediction = model.predict(input_df)

    price = np.expm1(prediction)[0]

    st.success(f"Estimated House Price: {format_indian_price(price)}")