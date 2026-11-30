# Sydney Housing Price Prediction

## Live Application

[Launch Sydney Property Analytics](https://sydney-property-analytics.streamlit.app)

Explore the interactive application and estimate property
prices across Bondi, Blacktown and Parramatta.

## Project Overview

This project explores the Sydney housing market through data analysis, visualisation and machine learning. It focuses on property sales across three Sydney suburbs: Bondi, Blacktown and Parramatta.

The main objective is to identify factors influencing property prices and develop a predictive model to estimate property sale prices.

This project was originally developed as part of my Machine Learning coursework at Deakin University and is included in my data analytics portfolio.

## Application Preview

![Sydney Housing Price Prediction Application](application_demo1.png)

The interactive Streamlit application estimates property prices
based on user-selected property characteristics.

**Example Prediction:** $1,392,190 AUD for a one-bedroom
townhouse in Bondi.

*This prediction is a model-generated estimate, not a professional property valuation.*
## Project Objectives

- Clean and preprocess real estate data.
- Explore property price trends across different suburbs.
- Identify relationships between property features and sale prices.
- Train and compare machine learning regression models.
- Develop an interactive property price prediction application.

## Technologies and Libraries Used

| Technology   | Purpose                               |
| ------------ | ------------------------------------- |
| Python       | Programming and data analysis         |
| Pandas       | Data cleaning and manipulation        |
| NumPy        | Numerical computations                |
| Matplotlib   | Data visualisation                    |
| Scikit-learn | Machine learning and model evaluation |
| Streamlit    | Interactive web application           |
| Joblib       | Model saving and loading              |
| JupyterLab   | Project development and analysis      |

## Dataset

The dataset contains property sales information from three Sydney suburbs:

- Bondi
- Blacktown
- Parramatta

The property features include suburb, property type, bedrooms, bathrooms, parking spaces, sale date and sale price.

## Project Methodology

### 1. Data Cleaning and Preprocessing

- Handling missing values.
- Removing unnecessary columns.
- Formatting numerical and date values.
- Encoding categorical variables.

### 2. Exploratory Data Analysis (EDA)

- Analysing property price distributions.
- Comparing property prices across suburbs.
- Exploring relationships between property features and sale prices.
- Visualising property sales trends.

### 3. Feature Engineering

Creating additional features, including total rooms and days since sale, to support predictive analysis.

### 4. Machine Learning Models

Three regression models were implemented and compared:

- Linear Regression
- Decision Tree Regression
- Random Forest Regression

Model performance was evaluated using Mean Absolute Error (MAE), Mean Squared Error (MSE), R² Score and cross-validation.

## Key Findings

- Bondi showed higher property prices and a wider price distribution compared with Blacktown and Parramatta.
- Property characteristics and location contributed to differences in sale prices.
- Random Forest Regression demonstrated the best overall predictive performance among the models compared.

## Interactive Application

A Streamlit application allows users to enter property details and receive an estimated sale price using the trained Random Forest model.

Users can select the suburb, property type, number of bedrooms, bathrooms, parking spaces and days since sale.

The predicted price is an analytical estimate and should not be considered a professional property valuation.

## Repository Structure

| File                          | Description                                 |
| ----------------------------- | ------------------------------------------- |
| sydney_housing_analysis.ipynb | Data analysis and machine learning notebook |
| sydney_housing_data.csv       | Housing dataset                             |
| random_forest_model.pkl       | Trained Random Forest model                 |
| app.py                        | Streamlit prediction application            |
| README.md                     | Project documentation                       |

## Running the Application

Install the required Python libraries and run the following command from the project directory:

`streamlit run app.py`

## Future Improvements

- Expand the dataset to include additional Sydney suburbs.
- Improve the interactive application interface.
- Explore additional property features.
- Develop an interactive housing market analytics dashboard.

