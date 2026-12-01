import streamlit as st
import pandas as pd
import joblib

# Load model and scaler
model = joblib.load("energy_prediction_model.pkl")
scaler = joblib.load("scaler.pkl")

st.set_page_config(
    page_title="Smart Home Energy Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 Smart Home Energy Consumption Prediction")

st.write(
    "Predict household energy consumption using appliance, season, temperature, date and time information."
)

# -------------------------------
# User Inputs
# -------------------------------

temperature = st.slider(
    "Outdoor Temperature (°C)",
    min_value=-10.0,
    max_value=40.0,
    value=20.0
)

household_size = st.selectbox(
    "Household Size",
    [1, 2, 3, 4, 5]
)

month = st.slider(
    "Month",
    1,
    12,
    6
)

day = st.slider(
    "Day",
    1,
    31,
    15
)

hour = st.slider(
    "Hour",
    0,
    23,
    12
)

appliance = st.selectbox(
    "Appliance Type",
    [
        "Computer",
        "Dishwasher",
        "Fridge",
        "Heater",
        "Lights",
        "Microwave",
        "Oven",
        "TV",
        "Washing Machine"
    ]
)

season = st.selectbox(
    "Season",
    [
        "Spring",
        "Summer",
        "Winter"
    ]
)

# -------------------------------
# Create Input Data
# -------------------------------

input_data = {
    "Outdoor Temperature (°C)": temperature,
    "Household Size": household_size,
    "Month": month,
    "Day": day,
    "Hour": hour,

    "Appliance Type_Computer": 0,
    "Appliance Type_Dishwasher": 0,
    "Appliance Type_Fridge": 0,
    "Appliance Type_Heater": 0,
    "Appliance Type_Lights": 0,
    "Appliance Type_Microwave": 0,
    "Appliance Type_Oven": 0,
    "Appliance Type_TV": 0,
    "Appliance Type_Washing Machine": 0,

    "Season_Spring": 0,
    "Season_Summer": 0,
    "Season_Winter": 0
}

# Encode appliance
if appliance != "Computer":
    input_data[f"Appliance Type_{appliance}"] = 1

# Encode season
if season != "Spring":
    input_data[f"Season_{season}"] = 1

input_df = pd.DataFrame([input_data])

# -------------------------------
# Prediction
# -------------------------------

if st.button("Predict Energy Consumption"):

    scaled_input = scaler.transform(input_df)

    prediction = model.predict(scaled_input)

    energy = prediction[0]

    st.success(
        f"Predicted Energy Consumption: {energy:.2f} kWh"
    )

    # Consumption Level

    if energy < 1.5:
        st.info("🟢 Low Energy Consumption")

    elif energy < 3.0:
        st.warning("🟡 Moderate Energy Consumption")

    else:
        st.error("🔴 High Energy Consumption")

    st.subheader("Recommendations")

    if energy >= 3:
        st.write(
            """
            - Turn off unused appliances.
            - Reduce peak-hour electricity usage.
            - Use energy-efficient devices.
            - Optimize heating and cooling usage.
            """
        )

    else:
        st.write(
            """
            - Energy usage is within a healthy range.
            - Continue efficient appliance usage.
            """
        )