# Customer Churn Prediction

A machine learning-powered web application that predicts whether a telecom customer is likely to discontinue their subscription. The application takes customer demographics, service details, and billing information as input and estimates the probability of churn.

Built using **Python, Scikit-learn, Flask, HTML, CSS, and JavaScript**, with an interactive frontend designed to make predictions easy to understand.

---

## Overview

Customer churn is a major challenge for subscription-based businesses. Identifying customers who are likely to leave helps businesses take proactive steps to improve customer retention.

This project provides a web-based solution that:

- Accepts customer information through an interactive form.
- Processes numerical and categorical features.
- Uses a trained machine learning model to predict customer churn.
- Displays the predicted churn probability.
- Classifies the customer based on a configurable prediction threshold.
- Presents results through a clean, responsive dashboard.

## Features

- **Churn Prediction:** Predicts whether a customer is likely to leave.
- **Probability Score:** Displays the estimated churn probability as a percentage.
- **Custom Decision Threshold:** Uses a threshold of `0.44` to classify predictions.
- **Customer Information Form:** Collects demographic, service, and billing details.
- **Interactive Dashboard:** Displays prediction results and supporting information.
- **Data Preprocessing:** Applies saved encoders and scaling transformations.
- **Responsive Interface:** Designed for desktop and smaller screen sizes.
- **Flask Backend:** Connects the frontend with the trained machine learning model.
- **Deployment Ready:** Configured to run as a Flask web application and deploy on Render.

## Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Backend | Flask |
| Data Processing | Pandas, NumPy |
| Frontend | HTML, CSS, JavaScript |
| Model Storage | Pickle |
| Deployment | Render |
| Version Control | Git, GitHub |

## How It Works

The application follows a simple prediction pipeline:

1. **Customer Input:** The user enters customer demographics, subscription details, and billing information.
2. **Data Preparation:** Numerical and categorical features are separated.
3. **Feature Transformation:** Numerical features are scaled using the saved scaler, while categorical features are encoded using the saved encoder.
4. **Prediction:** The transformed data is passed to the trained machine learning model.
5. **Probability Calculation:** The model generates a churn probability using `predict_proba()`.
6. **Classification:** The probability is compared against the configured threshold of `0.44`.
7. **Result Display:** The application displays the prediction and probability on the dashboard.

### Prediction Logic

The application uses the following decision rule:

- If churn probability is greater than or equal to `0.44`, the customer is classified as **Likely to Churn**.
- If churn probability is below `0.44`, the customer is classified as **Not Likely to Churn**.

The threshold is configurable in the Flask backend.

## Customer Input Features

The application accepts the following information:

**1. Numerical Features**
- Tenure
- Monthly Charges
- Total Charges

**2. Demographic Information**
- Gender
- Senior Citizen
- Partner
- Dependents

**3. Service Information**
- Phone Service
- Multiple Lines
- Internet Service
- Online Security
- Online Backup
- Device Protection
- Tech Support
- Streaming TV
- Streaming Movies

**4. Billing Information**
- Contract
- Paperless Billing
- Payment Method

## Project Structure

```text
Customer-Churn-Prediction/
│
├── app.py
│
├── churn_model.pkl
├── encoder.pkl
├── scaler.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── js/
│       └── script.js
│
├── requirements.txt
├── .gitignore
└── README.md
```

### Model Artifacts

| File | Purpose |
|---|---|
| `churn_model.pkl` | Trained machine learning model |
| `encoder.pkl` | Encodes categorical input features |
| `scaler.pkl` | Scales numerical input features |

**Important:** The model, encoder, and scaler must be compatible with one another. The application uses the same preprocessing order expected during model training.

## Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

```bash
cd Customer-Churn-Prediction
```

### 2. Create a Virtual Environment

For Windows:

```bash
py -3.11 -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

The application should now be running locally.

## Deployment

The application can be deployed using [Render](https://render.com/).

Typical deployment configuration:

| Setting | Value |
|---|---|
| Runtime | Python |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |
| Application Entry Point | `app.py` |

Make sure all required model artifacts are available to the deployed application.

## Health Check

The application provides a health-check endpoint:

```text
/health
```

It can be used to verify that the Flask application is responding.

## Important Notes

- The prediction threshold is currently set to `0.44`.
- Prediction quality depends on the trained model and the quality of input data.
- The probability represents the model's estimated likelihood of churn; it should not be interpreted as a guarantee.
- The model, encoder, and scaler should be generated from the same training pipeline.
- Do not commit sensitive credentials or private configuration files to GitHub.

## Future Improvements

- Add customer-level prediction history.
- Introduce model performance visualizations.
- Provide feature-importance explanations.
- Add batch prediction through CSV uploads.
- Build customer segmentation and retention recommendations.
- Add authentication and prediction history management.
- Monitor model performance and data drift over time.

## Project Goal

The goal of this project is to demonstrate how machine learning can be integrated into a practical web application to support customer retention decisions.

**Turning customer data into actionable churn insights.**

---

*Developed as a Machine Learning and Web Development project.*
