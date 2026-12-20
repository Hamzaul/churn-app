<div align="center">

# Customer Churn Predictor

### Turning customer data into decisions worth acting on.

A machine learning web app that estimates the likelihood of a telecom customer leaving a service, built with Python, Random Forest, and Flask.

[![Live Demo](https://img.shields.io/badge/Live_Demo-Visit_App-8F0B13?style=for-the-badge&logo=render&logoColor=white)](https://churn-app-tjvu.onrender.com/)
[![GitHub Repo](https://img.shields.io/badge/GitHub-Repository-252B2B?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Hamzaul/churn-app)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Render](https://img.shields.io/badge/Deployed_on-Render-46E3B7?style=flat-square&logo=render&logoColor=black)

<br>

<img src="assets/screenshot.png" alt="Customer Churn Predictor dashboard" width="850">

</div>

---

## The Idea

Customer churn is more than a cancelled subscription. For a business it means lost revenue, lower customer lifetime value, and missed chances to build long-term relationships.

What if a business could spot likely churn *before* the customer leaves?

**Customer Churn Predictor** takes customer information, runs it through a trained machine learning pipeline, and returns the probability of churn through a simple, interactive dashboard, not just a raw model output.

## Live Application

**[Open the live app](https://churn-app-tjvu.onrender.com/)**: enter a customer profile, adjust the numerical values and service selections, and generate a churn prediction.

> **Note:** The app is hosted on Render's free tier, so the first load may take a little while if the service has gone to sleep.

---

## Features

| Feature | Description |
| --- | --- |
| Churn Prediction | Estimates whether a customer is likely to leave |
| Probability Score | Shows the estimated probability of churn |
| Random Forest | Uses a trained Random Forest classifier |
| Custom Threshold | Applies a decision threshold of 0.44 instead of 0.50 |
| Feature Processing | Uses saved encoders and a scaler to transform inputs |
| Interactive Dashboard | Shows customer details and results together |
| Responsive UI | Works across different screen sizes |
| Live Deployment | Accessible online through Render |

## Tech Stack

| Layer | Technology | Responsibility |
| --- | --- | --- |
| Language | Python | Core application logic |
| ML Algorithm | Random Forest | Churn classification |
| Backend | Flask | Handles requests and predictions |
| Data Processing | NumPy, Pandas | Input preparation |
| Preprocessing | Scikit-learn | Encoding and scaling |
| Frontend | HTML, CSS, JavaScript | User interface |
| Model Persistence | Pickle | Stores trained model artifacts |
| Deployment | Render | Hosts the application |

---

## How the Prediction Works

```mermaid
flowchart TD
    A[Customer Profile] --> B[Numerical + Categorical Inputs]
    B --> C[Numerical Features]
    B --> D[Categorical Features]
    C --> E[Scaler]
    D --> F[Encoder]
    E --> G[Transformed Data]
    F --> G
    G --> H[Random Forest Model]
    H --> I[Churn Probability]
    I --> J{Probability >= 0.44?}
    J -- Yes --> K[Likely to Churn]
    J -- No --> L[Not Likely to Churn]
```

### The Decision Rule

The model generates a probability using `predict_proba()`, and the app applies this rule:

| Condition | Prediction |
| --- | --- |
| Churn probability ≥ 0.44 | Likely to Churn |
| Churn probability < 0.44 | Not Likely to Churn |

The threshold is configurable in the Flask backend.

**Why 0.44?** Using 44% instead of the default 50% shifts the classification boundary, which changes the balance between catching potential churners and avoiding false alarms. A lower threshold is not automatically better; its value depends on validation results and the business cost of each type of error.

---

## Customer Inputs

The prediction form has four sections:

| Section | Fields |
| --- | --- |
| **Numerical Metrics** | Tenure, Monthly Charges, Total Charges |
| **Demographics** | Gender, Senior Citizen, Partner, Dependents |
| **Service Portfolio** | Phone Service, Multiple Lines, Internet Service, Online Security, Online Backup, Device Protection, Tech Support, Streaming TV, Streaming Movies |
| **Billing & Agreement** | Contract, Paperless Billing, Payment Method |

---

## Project Structure

```text
churn-app/
├── app.py
├── churn_model.pkl
├── encoder.pkl
├── scaler.pkl
├── templates/
│   └── index.html
├── static/
│   ├── css/style.css
│   └── js/script.js
├── assets/
│   └── screenshot.png
├── requirements.txt
├── Procfile
├── .python-version
├── .gitignore
└── README.md
```

### Model Artifacts

| Artifact | Purpose |
| --- | --- |
| `churn_model.pkl` | Trained Random Forest model |
| `encoder.pkl` | Transforms categorical features |
| `scaler.pkl` | Scales numerical features |

These three files work together as one pipeline. Their feature order, encoding, and scaling must stay consistent with the original training process.

---

## Run It Locally

**1. Clone the repository**

```bash
git clone https://github.com/Hamzaul/churn-app.git
cd churn-app
```

**2. Create and activate a virtual environment**

```bash
# Windows
py -3.11 -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Start the app**

```bash
python app.py
```

**5. Open** [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

---

## Deployment

Deployed on **Render**.

| Configuration | Value |
| --- | --- |
| Hosting Platform | Render |
| Runtime | Python |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |
| Entry Point | `app.py` |
| Health Endpoint | `/health` |

The model artifacts must be present and accessible when the app starts.

---

## Good to Know

- A churn probability is an estimate, not a guarantee of customer behaviour.
- The 44% threshold controls the final classification, not the model's underlying probability.
- The model, encoder, and scaler must come from a compatible training pipeline.
- Predictions depend on the quality and distribution of the input data.
- This is a demonstration of predictive analytics, not a complete retention strategy.

## Roadmap

- [ ] Feature importance and model explainability
- [ ] Retention recommendations based on prediction results
- [ ] Batch predictions through CSV upload
- [ ] Prediction history and customer-level tracking
- [ ] Model evaluation dashboard (precision, recall, F1-score, ROC-AUC)
- [ ] Model monitoring and data drift detection
- [ ] Improved validation using unseen customer data

---

## A Note from the Developer

This project started with a simple question: **can customer data tell us who might leave before they actually do?**

Building it meant more than training a model. It meant connecting preprocessing with prediction, integrating everything into a Flask app, designing a usable interface, and deploying the full workflow. It's a practical step in exploring how machine learning moves beyond notebooks and becomes something people can interact with.

There's still plenty to improve, and that's part of the process.

---

<div align="center">

**Built with curiosity, Python, and a little bit of machine learning.**

**[Hamzaul Rahman](https://github.com/Hamzaul)**
<br>
<sub>B.Tech, Artificial Intelligence & Data Science</sub>

[Source Code](https://github.com/Hamzaul/churn-app) · [Live Demo](https://churn-app-tjvu.onrender.com/)

</div>
