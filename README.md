# ✦ Customer Churn Predictor

### Turning customer data into decisions worth acting on.

A machine learning web application that estimates the likelihood of a telecom customer leaving a service. Built with Python, Random Forest, and Flask, this project brings a trained ML model into an interactive web experience.

\<p align="center">

&#x20; \<a href="[https://churn-app-tjvu.onrender.com/](https://churn-app-tjvu.onrender.com/)">
&#x20;   \<img src="[https://img.shields.io/badge/🚀\_LIVE_DEMO-Visit_Application-8F0B13?style=for-the-badge](https://img.shields.io/badge/🚀_LIVE_DEMO-Visit_Application-8F0B13?style=for-the-badge)" alt="Live Demo"/>
&#x20; \</a>
&#x20; \<a href="[https://github.com/Hamzaul/churn-app](https://github.com/Hamzaul/churn-app)">
&#x20;   \<img src="[https://img.shields.io/badge/GitHub-Repository-252B2B?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-Repository-252B2B?style=for-the-badge\&logo=github)" alt="GitHub Repository"/>
&#x20; \</a>

\</p>

---

## ◈ The Idea

Customer churn is more than just a cancelled subscription. For a business, it can mean lost revenue, reduced customer lifetime value, and missed opportunities to build long-term relationships.

But what if businesses could identify potential churn before a customer actually leaves?

That is the idea behind this project.

**Customer Churn Predictor** takes customer information, processes it through a trained machine learning pipeline, and estimates the probability of churn.

Instead of presenting only a model output, the application makes the prediction accessible through a simple, interactive dashboard.

## ✧ Live Application

\<p align="center">
&#x20; \<a href="[https://churn-app-tjvu.onrender.com/](https://churn-app-tjvu.onrender.com/)">
&#x20;   \<img src="[https://img.shields.io/badge/OPEN_LIVE_APPLICATION-8F0B13?style=for-the-badge](https://img.shields.io/badge/OPEN_LIVE_APPLICATION-8F0B13?style=for-the-badge)" alt="Open Live Application"/>
&#x20; \</a>
\</p>

**Try it yourself:** Enter a customer profile, adjust the numerical values and service selections, and generate a churn prediction.

> Note: The deployed application may take a little time to respond if the hosting service has put it to sleep.

---

## ◈ What Can It Do?

| Feature               | Description                                                |
| --------------------- | ---------------------------------------------------------- |
| Churn Prediction      | Estimates whether a customer is likely to leave.           |
| Probability Score     | Displays the estimated probability of customer churn.      |
| Random Forest         | Uses a trained Random Forest classification model.         |
| Custom Threshold      | Applies a decision threshold of 0.44 (44%).                |
| Feature Processing    | Uses saved encoders and a scaler to transform inputs.      |
| Interactive Dashboard | Presents customer details and prediction results together. |
| Responsive UI         | Provides a clean interface across different screen sizes.  |
| Live Deployment       | Accessible online through Render.                          |

## ◈ Under the Hood

The application uses the following technologies:

\<p>
&#x20; \<img src="[https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=flat-square\&logo=python\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white](https://img.shields.io/badge/Flask-000000?style=flat-square\&logo=flask\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/Scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white](https://img.shields.io/badge/Scikit--learn-F7931E?style=flat-square\&logo=scikitlearn\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white](https://img.shields.io/badge/NumPy-013243?style=flat-square\&logo=numpy\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white](https://img.shields.io/badge/Pandas-150458?style=flat-square\&logo=pandas\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white](https://img.shields.io/badge/HTML5-E34F26?style=flat-square\&logo=html5\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white](https://img.shields.io/badge/CSS3-1572B6?style=flat-square\&logo=css3\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square\&logo=javascript\&logoColor=black)"/>
&#x20; \<img src="[https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=black](https://img.shields.io/badge/Render-46E3B7?style=flat-square\&logo=render\&logoColor=black)"/>
\</p>

| Layer             | Technology            | Responsibility                   |
| ----------------- | --------------------- | -------------------------------- |
| Language          | Python                | Core application logic           |
| ML Algorithm      | Random Forest         | Churn classification             |
| Backend           | Flask                 | Handles requests and predictions |
| Data Processing   | NumPy, Pandas         | Input preparation                |
| Preprocessing     | Scikit-learn          | Encoding and scaling             |
| Frontend          | HTML, CSS, JavaScript | User interface                   |
| Model Persistence | Pickle                | Stores trained model artifacts   |
| Deployment        | Render                | Hosts the application            |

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
```

### The Decision Rule

The model generates a probability using `predict_proba()`.

The application then applies the following rule:

| Condition                | Prediction          |
| ------------------------ | ------------------- |
| Churn probability ≥ 0.44 | Likely to Churn     |
| Churn probability < 0.44 | Not Likely to Churn |

The threshold is configurable in the Flask backend.

**Why 0.44?**

The application uses a decision threshold of 44% rather than the default 50%. This changes the classification boundary and can influence the balance between identifying potential churners and avoiding false alarms.

A lower threshold does not automatically mean a better model. Its effectiveness depends on validation results and the business cost of different prediction errors.

---

## ◈ Customer Information

The prediction form is organized into four sections.

### 01. Numerical Metrics

- Tenure
- Monthly Charges
- Total Charges

### 02. Customer Demographics

- Gender
- Senior Citizen
- Partner
- Dependents

### 03. Service Portfolio

- Phone Service
- Multiple Lines
- Internet Service
- Online Security
- Online Backup
- Device Protection
- Tech Support
- Streaming TV
- Streaming Movies

### 04. Billing & Agreement

- Contract
- Paperless Billing
- Payment Method

---

## ◈ Project Structure

```text
churn-app/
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
├── Procfile
├── .python-version
├── .gitignore
│
└── README.md
```

### Model Artifacts

The application loads three saved artifacts:

| Artifact          | Purpose                         |
| ----------------- | ------------------------------- |
| `churn_model.pkl` | Trained Random Forest model     |
| `encoder.pkl`     | Transforms categorical features |
| `scaler.pkl`      | Scales numerical features       |

These artifacts work together as one preprocessing and prediction pipeline. Their feature order, encoding configuration, and scaling configuration must remain consistent with the original training process.

---

## ◈ Run It Locally

Want to explore the project or run it on your own machine?

Follow these steps.

### 1. Clone the Repository

```bash
git clone https://github.com/Hamzaul/churn-app.git
```

```bash
cd churn-app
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

### 4. Start the Application

```bash
python app.py
```

### 5. Open the Application

Visit:

```text
http://127.0.0.1:5000/
```

That's it. Your local Customer Churn Predictor should now be running.

---

## ◈ Deployment

The application is deployed using **Render**.

| Configuration    | Value                             |
| ---------------- | --------------------------------- |
| Hosting Platform | Render                            |
| Runtime          | Python                            |
| Build Command    | `pip install -r requirements.txt` |
| Start Command    | `gunicorn app:app`                |
| Entry Point      | `app.py`                          |
| Health Endpoint  | `/health`                         |

The model artifacts must be present and accessible when the application starts.

---

## ◈ A Few Things Worth Knowing

- A churn probability is an estimate, not a guarantee of customer behaviour.
- The 44% threshold controls the final classification, not the model's underlying probability.
- The model, encoder, and scaler must come from a compatible training pipeline.
- Model predictions depend on the quality and distribution of the input data.
- This application is a demonstration of predictive analytics, not a substitute for a complete customer retention strategy.

## ◈ What's Next?

There is room to take this project further.

Some improvements worth exploring:

- [ ] Feature importance and model explainability.
- [ ] Customer retention recommendations based on prediction results.
- [ ] Batch predictions through CSV uploads.
- [ ] Prediction history and customer-level tracking.
- [ ] Model evaluation dashboard with precision, recall, F1-score, and ROC-AUC.
- [ ] Model monitoring and data drift detection.
- [ ] Improved validation using unseen customer data.

---

## ◈ A Note from the Developer

This project started with a simple question:

**Can we use customer data to identify who might leave before they actually do?**

Building it involved more than training a machine learning model. It also meant connecting preprocessing with prediction, integrating the model into a Flask application, designing a usable interface, and deploying the complete workflow.

It is a practical step in exploring how machine learning moves beyond notebooks and becomes something people can actually interact with.

There is still plenty to improve, and that is part of the process.

---

\<p align="center">

**Built with curiosity, Python, and a little bit of machine learning.**

&#x20; \<br/>

&#x20; \<a href="[https://github.com/Hamzaul](https://github.com/Hamzaul)">     \<strong>Hamzaul Rahman\</strong>   \</a>

&#x20; \<br/>

\<sub>Artificial Intelligence & Data Science\</sub>

\<br/>\<br/>

\<a href="[https://github.com/Hamzaul/churn-app](https://github.com/Hamzaul/churn-app)">Source Code\</a>
  ·  
\<a href="[https://churn-app-tjvu.onrender.com/](https://churn-app-tjvu.onrender.com/)">Live Demo\</a>

\</p>
