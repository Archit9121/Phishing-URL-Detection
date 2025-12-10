# Required Libraries
from flask import Flask, request, render_template
import numpy as np
import pandas as pd
from sklearn import metrics
import warnings
import pickle

from feature import FeatureExtraction  # Local module for feature extraction

# Suppress unwanted warning messages
warnings.filterwarnings('ignore')

# Load the pre-trained Gradient Boosting model
with open("../pickle/model1.pkl", "rb") as model_file:
    model = pickle.load(model_file)

# Initialize Flask web application
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def predict_url():
    if request.method == "POST":
        # Get the URL from the form input
        input_url = request.form["url"]

        # Extract features from the submitted URL
        feature_generator = FeatureExtraction(input_url)
        features = np.array(feature_generator.getFeaturesList()).reshape(1, -1)

        # Run prediction
        prediction = model.predict(features)[0]
        probability_phishing = model.predict_proba(features)[0, 0]
        probability_legit = model.predict_proba(features)[0, 1]

        # Construct human-readable result
        status = "It is {:.2f}% safe to proceed.".format(probability_phishing * 100)

        return render_template("index.html", xx=round(probability_legit, 2), url=input_url)

    # Initial rendering of page (GET request)
    return render_template("index.html", xx=-1)

if __name__ == "__main__":
    app.run(debug=True)
