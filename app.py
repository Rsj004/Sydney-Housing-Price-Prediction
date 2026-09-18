import joblib
import streamlit as st
import pandas as pb

model = joblib.load('random_forest_model.pkl')

st.title("Sydney Property Price Prediction")

st.write("Enter the property details below to predict the sale price.")

suburb = st.selectbox(
    "Suburb",
    ["Parramatta", "Blacktown", "Bondi"]
)

property_type = st.selectbox(
    "Property Type",
    ["Apartment", "House", "Townhouse", "Unit"]
)

bedrooms = st.number_input("Bedrooms", min_value=1, step=1)
bathrooms = st.number_input("Bathrooms", min_value=1, step=1)
parking = st.number_input("Parking Spaces", min_value=0, step=1)


days_since_sale = st.number_input(
    "Days Since Sale",
    min_value=0,
    step=1
)
total_rooms = bedrooms + bathrooms

if st.button("Predict Sale Price"):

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

    st.write("Predicted Sale Price: $", round(prediction, 2))