# 🏠 Smart Home Energy Consumption Prediction

## 📌 Project Overview

This project focuses on predicting household energy consumption using Machine Learning techniques. The objective is to analyze various factors such as appliance type, season, temperature, date, time, and household size to estimate energy usage accurately.

The project follows a complete Machine Learning pipeline including data preprocessing, feature engineering, model training, evaluation, comparison, and web application deployment using Streamlit.

---

## 🎯 Objectives

- Analyze smart home energy consumption data.
- Perform data cleaning and preprocessing.
- Apply feature engineering techniques.
- Train and evaluate multiple regression models.
- Compare model performance using standard evaluation metrics.
- Deploy the best-performing model using Streamlit.

---

## 📂 Dataset Information

Features used in the project:

- Appliance Type
- Time
- Date
- Outdoor Temperature (°C)
- Season
- Household Size

Target Variable:

- Energy Consumption (kWh)

---

## ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Streamlit
- Joblib

---

## 🔧 Data Preprocessing

The following preprocessing steps were applied:

- Missing value analysis
- Duplicate record checking
- Removal of Home ID
- Date conversion into:
  - Month
  - Day
- Time conversion into:
  - Hour
- One-Hot Encoding:
  - Appliance Type
  - Season
- Feature Scaling using StandardScaler
- Train-Test Split (80:20)

---

## 🤖 Machine Learning Models

The following regression models were implemented and compared:

### 1. Linear Regression
### 2. Decision Tree Regression
### 3. Random Forest Regression

---

## 📊 Model Performance

| Model | MAE | RMSE | R² Score |
|---------|---------|---------|---------|
| Linear Regression | 0.476 | 0.584 | **0.758** |
| Random Forest Regression | 0.489 | 0.607 | 0.738 |
| Decision Tree Regression | 0.653 | 0.848 | 0.488 |

---

## 🏆 Best Model

### Linear Regression

Performance:

- MAE = 0.476
- RMSE = 0.584
- R² Score = 0.758

Linear Regression achieved the highest R² score and lowest prediction error among all evaluated models and was selected as the final model.

---

## 📈 Visualizations

The project includes:

- Energy Consumption Distribution
- Correlation Heatmap
- Actual vs Predicted Plot
- Residual Plot
- Model Comparison Analysis
- Feature Importance Analysis

---

## 🌐 Streamlit Application

The Streamlit application allows users to:

- Select Appliance Type
- Choose Season
- Enter Temperature
- Enter Household Size
- Select Month, Day, and Hour

The app predicts:

✅ Energy Consumption (kWh)

✅ Consumption Category:
- Low
- Moderate
- High

✅ Energy Saving Recommendations

---

## 📁 Project Structure

```text
Smart_Home_Energy_Prediction/
│
├── app.py
├── energy_prediction_model.pkl
├── scaler.pkl
├── requirements.txt
│
├── dataset/
│
├── notebooks/
│   ├── Day1_EDA.ipynb
│   ├── Day2_Preprocessing.ipynb
│   ├── Day3_LinearRegression.ipynb
│   ├── Day4_ModelComparison.ipynb
│
├── screenshots/
│
├── report/
│
└── README.md
```

---

## 🚀 How to Run Locally

### Clone Repository

```bash
git clone https://github.com/your-username/Smart-Home-Energy-Prediction.git
```

### Move into Project Directory

```bash
cd Smart-Home-Energy-Prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit App

```bash
streamlit run app.py
```

---

## 📌 Key Learning Outcomes

- Exploratory Data Analysis (EDA)
- Data Cleaning
- Feature Engineering
- One-Hot Encoding
- Feature Scaling
- Regression Modeling
- Model Evaluation
- Streamlit Deployment
- Machine Learning Project Development

---

## 👨‍💻 Author

**Ashutosh**

Machine Learning Project

Smart Home Energy Consumption Prediction

---

## 📄 Conclusion

This project successfully developed a machine learning-based solution for predicting household energy consumption. Among the evaluated models, Linear Regression achieved the best performance with an R² score of 0.758, demonstrating its effectiveness for this dataset.