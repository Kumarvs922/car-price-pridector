# 🚗 Car Price Predictor

A Machine Learning web application that predicts the price of a used car based on its details such as company, model, year of purchase, fuel type, and kilometers driven.

Built using **Python, Scikit-learn, Streamlit, Pandas, and NumPy**.

---

## 📌 Features

- Predicts used car prices
- Simple and interactive Streamlit interface
- Machine Learning Linear Regression model
- Dynamic dropdown menus
- Fast predictions

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Pickle

---

## 📂 Project Structure

```
Car-Price-Predictor/
│
├── app.py
├── car predictor.ipynb
├── Cleaned car.csv
├── quikr_car.csv
├── LinearRegressionModel.pkl
├── README.md
└── requirements.txt
```

---

## 📊 Dataset

Dataset used:

- Quikr Used Car Dataset

After preprocessing:

- Missing values removed
- Price column cleaned
- Company names standardized
- Model names cleaned

Final cleaned dataset:

```
Cleaned car.csv
```

---

## 🤖 Machine Learning Model

Algorithm Used:

- Linear Regression

Workflow:

1. Load dataset
2. Data Cleaning
3. Feature Engineering
4. Train-Test Split
5. Model Training
6. Model Evaluation
7. Save Model using Pickle
8. Deploy with Streamlit

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/Kumarvs922/car-price-pridector.git
```

Go to project folder

```bash
cd car-price-predictor
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

If not, open

```
http://localhost:8501
```

---

## 📥 Input Parameters

- Company
- Model
- Year of Purchase
- Fuel Type
- Kilometers Driven

---

## 📈 Output

Predicted Used Car Price (₹)

Example:

```
Predicted Price

₹ 4,30,301
```

---

## 📦 Requirements

Create a file named **requirements.txt**

```
streamlit
pandas
numpy
scikit-learn
```

Install

```bash
pip install -r requirements.txt
```

---

## 📸 Application Preview

The application contains

- Company Dropdown
- Model Dropdown
- Purchase Year Dropdown
- Fuel Type Dropdown
- Kilometer Input
- Predict Price Button
- Predicted Price Display

---

## 👨‍💻 Author

**VICKY SHARMA**

B.Tech Computer Science Engineering

Ramgarh Engineering College

---

## ⭐ Future Improvements

- Random Forest Regressor
- XGBoost
- LightGBM
- Better UI Design
- Deploy on Streamlit Cloud
- Price Trend Charts
- Model Comparison

---

## 📄 License

This project is created for educational and learning purposes.