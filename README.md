# 💻 Laptop Price Predictor

A machine learning web application that predicts the price of a laptop based on its hardware specifications. Built using **Random Forest Regression** and deployed with **Streamlit**.

---

## Project Overview

Buying a laptop can be confusing — same specs, different prices across brands. This project solves that by training an ML model on 1,300+ real laptop listings to predict a fair price estimate based on the configuration you choose.

Just select your desired specs from the dropdowns and click **Predict Price** — the app instantly gives you the estimated price in INR.

---

## Live Demo

> Deployed on Streamlit Cloud — [Click here to try it out](https://laptop-price-predictor-8c4dmgfpqkiuoghnmmm3wc.streamlit.app/) 

---

## Project Structure

```
laptop-price-predictor/
│
├── app.py                          # Streamlit web app
├── laptop-price-predictor.ipynb    # Jupyter notebook (EDA + Model training)
├── laptop_data.csv                 # Raw dataset (1300+ laptop records)
├── df.pkl                          # Preprocessed dataframe (saved with Pickle)
├── pipe.pkl                        # Trained ML pipeline (saved with Pickle)
├── requirements.txt                # Python dependencies
├── setup.sh                        # Streamlit config for deployment
├── Procfile                        # For Heroku deployment
└── README.md
```

---

## How It Works

### 1. Data Preprocessing
- Loaded raw CSV data with 1,300+ laptop records
- Handled missing values and inconsistent entries
- Converted categorical columns (brand, GPU, OS, etc.) into numerical format using encoding techniques

### 2. Feature Engineering
- Created a new feature **PPI (Pixels Per Inch)** from screen resolution and display size
  ```
  PPI = sqrt(X_res² + Y_res²) / screen_size
  ```
- Applied **log transformation** on the target variable (price) to handle skewed distribution and improve model accuracy

### 3. Model Training
- Tested multiple regression algorithms
- Finalized **Random Forest Regression** — an ensemble method that combines multiple decision trees for robust and accurate predictions
- Built a **Scikit-learn Pipeline** combining preprocessing and the model for clean, reusable code

### 4. Deployment
- Saved the trained pipeline using **Pickle** (`pipe.pkl`) for fast loading without retraining
- Built an interactive **Streamlit** web app where users select specs via dropdowns and get instant price predictions

---

## Features Used for Prediction

| Feature           | Description |
|-------------------|---|
| Brand             | Laptop manufacturer (Dell, HP, Apple, etc.) |
| Type              | Gaming, Ultrabook, Notebook, etc. |
| RAM               | 2 GB to 64 GB |
| Weight            | In kg |
| Touchscreen       | Yes / No |
| IPS Display       | Yes / No |
| Screen Size       | 10 to 18 inches |
| Screen Resolution | 1920x1080, 4K, etc. |
| HDD               | 0 to 2048 GB |
| SSD               | 0 to 1024 GB |
| Processor         | Intel, Nvidia, AMD |

---

## 🛠️ Tech Stack

| Tool                | Purpose |
|---------------------|---|
| Python              | Core programming language |
| Pandas & NumPy      | Data manipulation |
| Scikit-learn        | ML model and pipeline |
| Matplotlib & Seaborn | Data visualization (EDA) |
| Streamlit           | Web app frontend |
| Pickle              | Model serialization |
| Google Collab       | Experimentation and EDA |

---



## Model Performance

- Algorithm: **Random Forest Regression**
- Target: Log-transformed price (converted back to INR on prediction)
- The model was selected after comparing multiple regressors based on R² score and MAE

---

## Dataset

- Source: Scraped laptop listings data
- Records: **1,300+ laptops**
- File: `laptop_data.csv`

---

