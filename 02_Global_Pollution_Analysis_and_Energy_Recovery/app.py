
import streamlit as st
import requests


# --------------------------------
# 1. Page configuration
# --------------------------------

st.set_page_config(
    page_title="Global Pollution Predictor",
    page_icon="🌍",
    layout="centered"
)


# --------------------------------
# 2. Application title
# --------------------------------

st.title("🌍 Global Pollution Predictor")

st.write(
    "Enter environmental information to predict "
    "the Air Pollution Index."
)

st.info(
    "This application uses a trained Linear Regression model. "
    "Country is collected for display only; it is not used "
    "by the current model."
)


# --------------------------------
# 3. API URL
# --------------------------------

API_URL = "http://127.0.0.1:8000/predict"


# --------------------------------
# 4. User input form
# --------------------------------

with st.form("pollution_form"):

    st.subheader("Country Information")

    country = st.text_input(
        "Country",
        placeholder="Example: India"
    )

    year = st.number_input(
        "Year",
        min_value=1900,
        max_value=2200,
        value=2025,
        step=1
    )

    st.subheader("Environmental Information")

    col1, col2 = st.columns(2)

    with col1:

        water_pollution = st.number_input(
            "Water Pollution Index",
            value=0.0
        )

        soil_pollution = st.number_input(
            "Soil Pollution Index",
            value=0.0
        )

        industrial_waste = st.number_input(
            "Industrial Waste (tons)",
            value=0.0
        )

        energy_recovered = st.number_input(
            "Energy Recovered (GWh)",
            value=0.0
        )

        co2_emissions = st.number_input(
            "CO2 Emissions (MT)",
            value=0.0
        )

    with col2:

        renewable_energy = st.number_input(
            "Renewable Energy (%)",
            value=0.0
        )

        plastic_waste = st.number_input(
            "Plastic Waste Produced (tons)",
            value=0.0
        )

        energy_consumption = st.number_input(
            "Energy Consumption Per Capita (MWh)",
            value=0.0
        )

        population = st.number_input(
            "Population (millions)",
            value=0.0
        )

        gdp = st.number_input(
            "GDP Per Capita (USD)",
            value=0.0
        )

    # Submit button
    submit = st.form_submit_button(
        "Predict Air Pollution Index",
        use_container_width=True
    )


# --------------------------------
# 5. Send data to FastAPI
# --------------------------------

if submit:

    if not country.strip():
        st.warning("Please enter a country name.")

    else:

        # Prepare API request
        input_data = {

            "year": int(year),

            "water_pollution_index": water_pollution,
            "soil_pollution_index": soil_pollution,

            "industrial_waste_tons": industrial_waste,
            "energy_recovered_gwh": energy_recovered,

            "co2_emissions_mt": co2_emissions,
            "renewable_energy_percent": renewable_energy,

            "plastic_waste_tons": plastic_waste,
            "energy_consumption_per_capita_mwh": energy_consumption,

            "population_millions": population,
            "gdp_per_capita_usd": gdp
        }

        try:

            with st.spinner("Predicting..."):

                response = requests.post(
                    API_URL,
                    json=input_data,
                    timeout=30
                )

            # Check API response
            response.raise_for_status()

            result = response.json()

            prediction = result[
                "predicted_air_pollution_index"
            ]

            # Display prediction
            st.success("Prediction completed!")

            st.metric(
                label=f"Predicted Air Pollution Index — {country}",
                value=prediction
            )

            st.caption(f"Selected year: {int(year)}")

            st.warning(
                "This is a model estimate, not an official "
                "air-quality measurement or health assessment."
            )

        except requests.exceptions.RequestException as e:

            st.error(
                f"Could not connect to the FastAPI server: {e}"
            )

        except (KeyError, ValueError) as e:

            st.error(f"Invalid API response: {e}")

# very good working 