import joblib
import streamlit as st
import pandas as pb

# Page configuration
st.set_page_config(
    page_title="Sydney Housing Analytics",
    page_icon="🏠",
    layout="wide"
)

# Load trained model
model = joblib.load('random_forest_model.pkl')

# Main heading
st.title("🏠 Sydney Housing Market Analytics")

st.markdown(
    "Explore property prices across Sydney using machine learning."
)

st.divider()

# Sidebar
with st.sidebar:
    st.header("About the Project")

    st.write(
        "This application estimates property sale prices "
        "using historical Sydney housing data."
    )

    st.subheader("Prediction Model")
    st.write("Random Forest Regression")

    st.subheader("Suburbs Covered")
    st.write("• Bondi")
    st.write("• Blacktown")
    st.write("• Parramatta")

    st.divider()

    st.caption("Data Analytics and Machine Learning Portfolio Project")

# Property details
st.header("Property Details")

col1, col2 = st.columns(2)

with col1:
    suburb = st.selectbox(
        "Suburb",
        ["Parramatta", "Blacktown", "Bondi"]
    )

    bedrooms = st.number_input(
        "Bedrooms", min_value=1, step=1
    )

    parking = st.number_input(
        "Parking Spaces", min_value=0, step=1
    )

with col2:
    property_type = st.selectbox(
        "Property Type",
        ["Apartment", "House", "Townhouse", "Unit"]
    )

    bathrooms = st.number_input(
        "Bathrooms", min_value=1, step=1
    )

    days_since_sale = st.number_input(
        "Days Since Sale", min_value=0, step=1
    )

total_rooms = bedrooms + bathrooms

st.divider()

# Property price prediction
if st.button("Predict Property Price", type="primary"):

    input_data = pb.DataFrame({
        'Bedrooms': [bedrooms],
        'Bathrooms': [bathrooms],
        'Parking': [parking],
        'Days_Since_Sale': [days_since_sale],
        'Total_Rooms': [total_rooms],
        'Suburb_Bondi': [suburb == "Bondi"],
        'Suburb_Parramatta': [suburb == "Parramatta"],
        'Property_type_House': [property_type == "House"],
        'Property_type_Townhouse': [property_type == "Townhouse"],
        'Property_type_Unit': [property_type == "Unit"]
    })

    prediction = model.predict(input_data)[0]

    st.success("Property price estimation completed")

    st.metric(
        label="Estimated Property Value (AUD)",
        value=f"${prediction:,.2f}"
    )

    st.info(
        f"Estimated value for a {bedrooms}-bedroom "
        f"{property_type.lower()} in {suburb}."
    )

st.divider()

st.caption(
    "Disclaimer: Predictions are based on historical data "
    "and are not professional property valuations."
)
