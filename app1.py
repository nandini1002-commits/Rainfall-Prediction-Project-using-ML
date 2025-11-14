from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__, template_folder="Templates")  # Your folder with index.html

# Load all trained models
models = {
    "Linear Regression": pickle.load(open("rainfall_regression.pkl", "rb")),
    "Random Forest": pickle.load(open("rainfall_rf.pkl", "rb")),
    "XGBoost": pickle.load(open("rainfall_xgb.pkl", "rb"))
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Collect input from form
        temparature = float(request.form["temparature"])
        humidity = float(request.form["humidity"])
        windspeed = float(request.form["windspeed"])
        cloud = float(request.form["cloud"])
        sunshine = float(request.form["sunshine"])
        winddirection = float(request.form["winddirection"])
        model_name = request.form["model_name"]

        # Prepare input array
        input_data = np.array([[temparature, humidity, windspeed, cloud, sunshine, winddirection]])

        # Select model
        model = models[model_name]

        # Predict rainfall in mm
        prediction = model.predict(input_data)[0]

        return render_template("index.html", result=f"Predicted Rainfall: {prediction:.2f} mm using {model_name}")

    except Exception as e:
        return render_template("index.html", result=f"Error: {str(e)}")

if __name__ == "__main__":
    app.run(debug=True)
