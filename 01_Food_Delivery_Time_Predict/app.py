
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Food Delivery Time Prediction",
    page_icon="🍔",
    layout="centered"
)
# FastAPI URL
API_URL = "http://api:8000/predict"

# Application title
st.title("🍔 Food Delivery Time Prediction")
st.write("Predict estimated food delivery time using Machine Learning.")

st.divider()

# Input form
with st.form("delivery_form"):

    st.subheader("Enter Delivery Details")

    distance = st.number_input(
        "Distance (km)",
        min_value=0.0,
        value=5.5
    )

    weather = st.selectbox(
        "Weather Conditions",
        ["Sunny", "Cloudy", "Rainy", "Snowy"]
    )

    traffic = st.selectbox(
        "Traffic Conditions",
        ["Low", "Medium", "High"]
    )

    experience = st.number_input(
        "Delivery Person Experience",
        min_value=0.0,
        value=3.0
    )

    priority = st.selectbox(
        "Order Priority",
        ["Low", "Medium", "High"]
    )

    order_time = st.selectbox(
        "Order Time",
        ["Morning", "Afternoon", "Evening", "Night"]
    )

    vehicle = st.selectbox(
        "Vehicle Type",
        ["Bike", "Scooter", "Car"]
    )

    restaurant_rating = st.number_input(
        "Restaurant Rating",
        min_value=0.0,
        max_value=5.0,
        value=4.5
    )

    order_cost = st.number_input(
        "Order Cost",
        min_value=0.0,
        value=350.0
    )

    # Submit button
    submit = st.form_submit_button(
        "Predict Delivery Time",
        use_container_width=True
    )


# Make prediction
if submit:

    # Prepare input data
    input_data = {
        "Distance": distance,
        "Weather_Conditions": weather,
        "Traffic_Conditions": traffic,
        "Delivery_Person_Experience": experience,
        "Order_Priority": priority,
        "Order_Time": order_time,
        "Vehicle_Type": vehicle,
        "Restaurant_Rating": restaurant_rating,
        "Order_Cost": order_cost
    }

    try:

        with st.spinner("Predicting delivery time..."):

            response = requests.post(
                API_URL,
                json=input_data,
                timeout=10
            )

        # Check API response
        if response.status_code == 200:

            result = response.json()

            st.success("Prediction completed successfully!")

            st.metric(
                label="Predicted Delivery Time",
                value=f"{result['predicted_delivery_time']} minutes"
            )

        else:

            st.error(f"API Error: {response.status_code}")
            st.write(response.text)

    except requests.exceptions.ConnectionError:

        st.error(
            "Cannot connect to FastAPI. "
            "Please make sure your FastAPI server is running."
        )

    except requests.exceptions.RequestException as error:

        st.error(f"Request failed: {error}")
