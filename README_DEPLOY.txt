CUSTOMER CHURN FLASK APP - RENDER

1. Put churn_model.pkl, encoder.pkl and scaler.pkl in this project root.
2. Confirm the three files were exported from the same Colab training run.
3. Confirm scikit-learn compatibility:
   In Colab run: import sklearn; print(sklearn.__version__)
   Pin that exact version in requirements.txt, e.g. scikit-learn==X.Y.Z
   Replace X.Y.Z with the actual version printed by your Colab runtime.
4. Install locally:
   pip install -r requirements.txt
5. Run locally:
   python app.py
   Open http://127.0.0.1:5000
6. Push the project to GitHub, including the three .pkl files if they are
   small enough and you are comfortable making them part of that repository.
7. In Render create a new Web Service and connect the GitHub repository.
   Build command: pip install -r requirements.txt
   Start command: gunicorn app:app

FEATURE ORDER:
Numeric: tenure, MonthlyCharges, TotalCharges
Categorical: gender, SeniorCitizen, Partner, Dependents, PhoneService,
MultipleLines, InternetService, OnlineSecurity, OnlineBackup,
DeviceProtection, TechSupport, StreamingTV, StreamingMovies, Contract,
PaperlessBilling, PaymentMethod

The app uses a 0.44 probability threshold, matching the notebook.
