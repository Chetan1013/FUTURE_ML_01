# FUTURE_ML_01 — Retail Sales Forecasting & Business Insights

## 📌 Project Overview

This project is developed as part of the **Future Interns Machine Learning Internship Task 1**.

The objective of this project is to build a **Retail Sales Forecasting System** using historical Superstore sales data and Machine Learning techniques.

The system analyzes past sales trends, identifies seasonal patterns, and predicts future sales to help businesses make better operational and financial decisions.

---

# 🎯 Business Problem

Retail businesses often struggle with:

* Overstocking products
* Inventory shortages
* Poor demand planning
* Revenue fluctuations
* Inefficient staffing decisions

Accurate sales forecasting helps businesses:

* Plan inventory efficiently
* Optimize staffing
* Improve budgeting
* Reduce operational losses
* Increase customer satisfaction

This project provides a business-friendly forecasting solution using Machine Learning and Time-Series Analysis.

---

# 📂 Dataset Used

Dataset: **Sample - Superstore Dataset**

The dataset contains:

* Order Dates
* Sales
* Profit
* Product Categories
* Regions
* Customer Segments
* Shipping Information

Dataset Features:

* 9,994 rows
* 21 columns
* Real retail business transaction data

---

# 🛠️ Technologies & Libraries Used

## Programming Language

* Python

## Libraries

* Pandas
* NumPy
* Matplotlib
* Seaborn
* Prophet
* Scikit-learn

## Deployment

* Streamlit

---

# 📊 Project Workflow

## 1️⃣ Data Collection

Imported the Superstore sales dataset for analysis and forecasting.

---

## 2️⃣ Data Preprocessing

Performed:

* Missing value handling
* Duplicate removal
* Date conversion
* Sorting time-series data

---

## 3️⃣ Exploratory Data Analysis (EDA)

Analyzed:

* Sales trends over time
* Monthly sales performance
* Region-wise sales
* Category-wise sales
* Profit distribution

Visualizations were created to understand business performance patterns.

---

## 4️⃣ Feature Engineering

Created time-based features such as:

* Year
* Month
* Quarter
* Day of Week
* Lag Features
* Rolling Mean Features

These features improve forecasting accuracy.

---

## 5️⃣ Forecasting Model

Implemented the **Prophet Time-Series Forecasting Model** to:

* Capture seasonality
* Detect trends
* Predict future sales

Future sales were forecasted for upcoming business periods.

---

## 6️⃣ Model Evaluation

Evaluated forecasting performance using:

* MAE (Mean Absolute Error)
* RMSE (Root Mean Squared Error)

---

## 7️⃣ Streamlit Dashboard

Built an interactive dashboard to:

* Visualize sales trends
* Display business KPIs
* Show future forecasts
* Filter data by category and region

---

# 📈 Key Visualizations

The project includes:

* Daily Sales Trend
* Monthly Sales Analysis
* Category-wise Sales
* Region-wise Sales
* Actual vs Predicted Sales
* Forecast Trend Graph
* Forecast Components Visualization

---

# 🔮 Forecasting Results

The Prophet model successfully identified:

* Sales growth trends
* Seasonal business patterns
* Future sales demand fluctuations

The model predicts stable future sales growth for the business.

---

# 💡 Business Insights

## Key Findings

* Technology products generated the highest revenue.
* Western region contributed the highest sales.
* Sales increased significantly during year-end periods.
* Seasonal trends strongly affected business performance.

## Business Recommendations

* Increase inventory before high-demand periods.
* Allocate resources based on seasonal forecasts.
* Focus marketing efforts on high-performing regions.
* Improve stock planning using demand predictions.

---

# 🚀 Streamlit Dashboard Features

The dashboard provides:

* Interactive filters
* KPI metrics
* Forecast visualizations
* Downloadable forecast data
* Business insights

---

# 📷 Project Screenshots

Add screenshots here:

* Dashboard Home
* Forecast Graph
* Sales Trend Analysis
* KPI Cards

---

# 📁 Project Structure

```text id="bbpk7t"
FUTURE_ML_01/
│
├── data/
│   └── Sample - Superstore.csv
│
├── notebooks/
│   └── sales_forecasting.ipynb
│
├── dashboard/
│   └── app.py
│
├── outputs/
│   ├── charts/
│   ├── forecasts/
│   └── metrics/
│
├── screenshots/
│
├── README.md
├── requirements.txt
└── presentation.pptx
```

---

# ▶️ How to Run the Project

## Step 1 — Install Dependencies

```bash id="0y79fi"
pip install pandas numpy matplotlib seaborn prophet scikit-learn streamlit
```

---

## Step 2 — Run Jupyter Notebook

```bash id="5ez0eg"
jupyter notebook
```

Open:

```text id="a0ok9y"
sales_forecasting.ipynb
```

---

## Step 3 — Run Streamlit Dashboard

```bash id="x57j6q"
streamlit run app.py
```

---

# 📌 Future Improvements

Possible future enhancements:

* Deep Learning Forecasting (LSTM)
* Power BI Integration
* Real-Time Sales Monitoring
* Inventory Optimization System
* Cloud Deployment

---

# 🎯 Internship Task Objective Achieved

This project successfully fulfills all requirements of:

### Future Interns — Machine Learning Task 1

Including:

* Sales Forecasting
* Time-Series Analysis
* Feature Engineering
* Business Insights
* Visualization
* Machine Learning Modeling
* Interactive Dashboard

---

# 👨‍💻 Author

**MYLAVARAPU CHETAN SAI PAVAN KUMAR**

Machine Learning Intern — Future Interns

---

# 📬 Contact

* LinkedIn:https://www.linkedin.com/in/chetan-mylavarapu-554847336
* GitHub:https://github.com/Chetan1013

---

# ⭐ Acknowledgements

Special thanks to:

* Future Interns
* Open-source ML community
* Kaggle Dataset Contributors
