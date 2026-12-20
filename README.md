# ✦ Customer Churn Predictor

### Turning customer data into decisions worth acting on.

A machine learning web application that estimates the likelihood of a telecom customer leaving a service. Built with Python, Random Forest, and Flask, this project brings a trained ML model into an interactive web experience.

[![Live Demo](https://img.shields.io/badge/🚀_LIVE_DEMO-Visit_Application-8F0B13?style=for-the-badge)](https://churn-app-tjvu.onrender.com/)
[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-252B2B?style=for-the-badge&logo=github)](https://github.com/Hamzaul/churn-app)

---

## ◈ The Idea

Customer churn is more than just a cancelled subscription. For a business, it can mean lost revenue, reduced customer lifetime value, and missed opportunities to build long-term relationships.

But what if businesses could identify potential churn before a customer actually leaves?

That is the idea behind this project.

**Customer Churn Predictor** takes customer information, processes it through a trained machine learning pipeline, and estimates the probability of churn.

Instead of presenting only a model output, the application makes the prediction accessible through a simple, interactive dashboard.

## ✧ Live Application

[![Open Live Application](https://img.shields.io/badge/OPEN_LIVE_APPLICATION-8F0B13?style=for-the-badge)](https://churn-app-tjvu.onrender.com/)

**Try it yourself:** Enter a customer profile, adjust the numerical values and service selections, and generate a churn prediction.

> Note: The deployed application may take a little time to respond if the hosting service has put it to sleep.

---

## ◈ What Can It Do?

| Feature | Description |
| --- | --- |
| Churn Prediction | Estimates whether a customer is likely to leave. |
| Probability Score | Displays the estimated probability of customer churn. |
| Random Forest | Uses a trained Random Forest classification model. |
| Custom Threshold | Applies a decision threshold of 0.44 (44%). |
| Feature Processing | Uses saved encoders and a scaler to transform inputs. |
| Interactive Dashboard | Presents customer details and prediction results together. |
| Responsive UI | Provides a clean interface across different screen sizes. |
| Live Deployment | Accessible online through Render. |

## ◈ Under the Hood

The application uses the following technologies:

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Render](https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=black)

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

## ◈ Understanding the Prediction

The application follows a preprocessing and prediction pipeline.

```text
       CUSTOMER PROFILE
              │
              ▼
     Numerical + Categorical
             Inputs
              │
              ▼
       FEATURE PREPARATION
              │
       ┌──────┴──────┐
       ▼             ▼
   Numerical     Categorical
    Features       Features
       │             │
       ▼             ▼
     Scaler        Encoder
       │             │
       └──────┬──────┘
              │
              ▼
       TRANSFORMED DATA
              │
              ▼
       RANDOM FOREST
          MODEL
              │
              ▼
       CHURN PROBABILITY
              │
              ▼
       DECISION THRESHOLD
            0.44
              │
       ┌──────┴──────┐
       ▼             ▼
    Probability    Probability
      ≥ 0.44         < 0.44
       │               │
       ▼               ▼
   LIKELY TO       NOT LIKELY
     CHURN          TO CHURN