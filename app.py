import pickle
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Car Price Predictor", page_icon="🚗", layout="centered")

@st.cache_data
def load_data():
    # Keep this CSV in the same folder as app.py
    data = pd.read_csv("Cleaned car.csv")
    data = data.drop(columns=["Unnamed: 0"], errors="ignore")
    return data

@st.cache_resource
def load_model():
    # Keep this pkl in the same folder as app.py
    return pickle.load(open("LinearRegressionModel.pkl", "rb"))

try:
    car = load_data()
    model = load_model()

    st.markdown(
        """
        <div style='background-color:#f2f2f2; padding:20px; border-radius:8px; text-align:center;'>
            <h1 style='color:black;'>Welcome to Car Price Predictor</h1>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    companies = sorted(car["company"].unique())
    company = st.selectbox("Select Company:", companies)

    models = sorted(car[car["company"] == company]["name"].unique())
    car_model = st.selectbox("Select Model:", models)

    years = sorted(car["year"].unique(), reverse=True)
    year = st.selectbox("Select Year of Purchase:", years)

    fuel_types = sorted(car["fuel_type"].unique())
    fuel_type = st.selectbox("Select Fuel Type:", fuel_types)

    kms_driven = st.number_input(
        "Enter Number of Kilometers travelled:",
        min_value=0,
        max_value=1000000,
        value=12000,
        step=1000
    )

    if st.button("Predict Price", use_container_width=True):
        input_data = pd.DataFrame(
            [[car_model, company, year, kms_driven, fuel_type]],
            columns=["name", "company", "year", "kms_driven", "fuel_type"]
        )

        prediction = model.predict(input_data)[0]
        prediction = max(0, prediction)

        st.success(f"Estimated Car Price: ₹{int(prediction):,}")

except FileNotFoundError as e:
    st.error("File missing. Put these files in the same folder as app.py:")
    st.code("Cleaned car.csv\nLinearRegressionModel.pkl")
    st.write("First run your notebook to create both files.")
except Exception as e:
    st.error("Something went wrong:")
    st.code(str(e))
