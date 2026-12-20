from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from flask import Flask, render_template, request

BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__)

# These must be the fitted artifacts exported from your Colab notebook.
model = joblib.load(BASE_DIR / "churn_model.pkl")
encoder = joblib.load(BASE_DIR / "encoder.pkl")
scaler = joblib.load(BASE_DIR / "scaler.pkl")

# Keep these orders exactly aligned with the notebook.
NUM_COLS = ["tenure", "MonthlyCharges", "TotalCharges"]

CAT_COLS = [
    "gender",
    "SeniorCitizen",
    "Partner",
    "Dependents",
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaperlessBilling",
    "PaymentMethod",
]

CHURN_THRESHOLD = 0.44


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    form_data = {}

    if request.method == "POST":
        form_data = request.form.to_dict()

        try:
            numeric_data = {
                "tenure": float(request.form["tenure"]),
                "MonthlyCharges": float(request.form["MonthlyCharges"]),
                "TotalCharges": float(request.form["TotalCharges"]),
            }

            if not 0 <= numeric_data["tenure"] <= 100:
                raise ValueError("Tenure must be between 0 and 100 months.")
            if numeric_data["MonthlyCharges"] < 0 or numeric_data["TotalCharges"] < 0:
                raise ValueError("Charges cannot be negative.")

            categorical_data = {col: request.form[col] for col in CAT_COLS}

            # Construct DataFrames in the same column order used during training.
            num_df = pd.DataFrame([numeric_data], columns=NUM_COLS)
            cat_df = pd.DataFrame([categorical_data], columns=CAT_COLS)

            scaled_num = scaler.transform(num_df)
            encoded_cat = encoder.transform(cat_df)

            # The notebook combines numeric features first, then encoded categories.
            model_input = np.hstack([scaled_num, encoded_cat])

            churn_probability = float(model.predict_proba(model_input)[0][1])
            prediction = int(churn_probability >= CHURN_THRESHOLD)

            result = {
                "prediction": prediction,
                "probability": round(churn_probability * 100, 2),
                "threshold": CHURN_THRESHOLD,
            }

        except KeyError as exc:
            error = f"Missing input field: {exc.args[0]}"
        except ValueError as exc:
            error = str(exc)
        except Exception:
            app.logger.exception("Prediction failed")
            error = (
                "Prediction could not be completed. Check that the three model "
                "files match the notebook's fitted model, encoder and scaler."
            )

    return render_template("index.html", result=result, error=error, form_data=form_data)


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
