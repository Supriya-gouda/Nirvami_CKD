from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import pickle

# Initialize Flask app
app = Flask(__name__)

# Load trained model
model = pickle.load(open('CKD.pkl', 'rb'))

# Define feature order based on your trained model
FEATURE_COLUMNS = [
    'red_blood_cells',
    'pus_cell',
    'blood_glucose_random',
    'blood_urea',
    'pedal_edema',
    'anemia',
    'diabetesmellitus',
    'coronary_artery_disease'
]

# ===========================
# ROUTES
# ===========================

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/Prediction', methods=['GET', 'POST'])
def prediction():
    return render_template('indexnew.html')

@app.route('/Home', methods=['GET', 'POST'])
def my_home():
    return render_template('home.html')

@app.route('/Portal', methods=['GET', 'POST'])
def portal():
    return render_template('index1.html')


# ===========================
# PREDICT FUNCTION
# ===========================
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Read values from form
        input_features = [float(x) for x in request.form.values()]
        
        # Ensure correct feature order
        df = pd.DataFrame([input_features], columns=FEATURE_COLUMNS)

        # Make prediction
        prediction = model.predict(df)[0]
        probability = model.predict_proba(df)[0][prediction]

        # Interpret result
        if prediction == 1:
            result_text = (
                "⚠️ The patient is likely to have Chronic Kidney Disease (CKD)."
                "<br><strong>Important Notice:</strong> Based on the provided parameters, "
                "our AI model indicates a higher likelihood of CKD. Please consult a healthcare professional for confirmation."
            )
            color = "danger"
        else:
            result_text = (
                "✅ The patient is unlikely to have Chronic Kidney Disease (CKD)."
                "<br><strong>Note:</strong> This is only a prediction. For accurate diagnosis, consult a medical expert."
            )
            color = "success"

        return render_template(
            'result.html',
            prediction_text=result_text,
            probability=f"{probability * 100:.2f}%",
            color=color
        )

    except Exception as e:
        return render_template('result.html', prediction_text=f"Error: {str(e)}")


# ===========================
# MAIN FUNCTION
# ===========================
if __name__ == '__main__':
    app.run(debug=True)
