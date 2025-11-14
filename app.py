from flask import Flask, render_template, request
import pickle
import pandas as pd
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def predict_page():
    if request.method == 'POST':
        try:
            features = [
                float(request.form['pressure']),
                float(request.form['dewpoint']),
                float(request.form['humidity']),
                float(request.form['cloud']),
                float(request.form['sunshine']),
                float(request.form['winddirection']),
                float(request.form['windspeed']),
            ]

            # Get selected model name from the form
            selected_model_file = request.form['model_name']
            model_path = os.path.join(app.root_path, "models", selected_model_file)

            # Load selected model
            with open(model_path, "rb") as file:
                model_data = pickle.load(file)

            model = model_data['model']
            feature_names = model_data['feature_names']

            # Prepare input for prediction
            input_df = pd.DataFrame([features], columns=feature_names)
            prediction = model.predict(input_df)[0]
            probability = model.predict_proba(input_df)[0][1]
            confidence = round(probability * 100, 2)

            # Result message
            if prediction == 1:
                result = f"🌦 Rain is likely today ({confidence}%)"
            else:
                result = f"☀ No rain today ({100 - confidence}%)"

            return f"""
	    <!DOCTYPE html>
            <html lang="en">
            <head>
              <meta charset="UTF-8">
              <title>Rainfall Prediction Result</title>
              <style>
                body {{
                  background-image: url('https://thumbs.dreamstime.com/b/sun-blue-sky-white-clouds-vector-illustration-sunny-day-morning-cartoon-flat-style-159802224.jpg');
                  background-size: cover;
                  background-position: center;
                  height: 100vh;
                  margin: 0;
                  font-family: 'Segoe UI', sans-serif;
                  color: black;
                  display: flex;
                  justify-content: center;
                  align-items: center;
                  flex-direction: column;
                }}
                .glass {{
                  background: rgba(255, 255, 255, 0.15);
                  backdrop-filter: blur(12px);
                  border-radius: 20px;
                  padding: 40px 60px;
                  text-align: center;
                  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.37);
                }}
                h2 {{
                  font-size: 2rem;
                }}
              </style>
            </head>
            <body>
              <div class="glass">
                <h2> Prediction Result</h2>
                <h1>{result}</h1>
              </div>
            </body>
            </html>

            <a href="/">Go Back</a>
            """

        except Exception as e:
            return f"Error: {e}"

    return render_template("predict.html")

if __name__ == "__main__":
    app.run(debug=True)
