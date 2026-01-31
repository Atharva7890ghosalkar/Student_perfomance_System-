from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)
model = joblib.load("Model/student_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    age = int(request.form["age"])
    studytime = int(request.form["studytime"])
    failures = int(request.form["failures"])
    absences = int(request.form["absences"])
    g1 = int(request.form["g1"])
    g2 = int(request.form["g2"])

    data = np.array([[age, studytime, failures, absences, g1, g2]])
    prediction = model.predict(data)[0]

    result = "PASS ✅" if prediction == 1 else "FAIL ❌"
    return render_template("index.html", prediction=result)

if __name__ == "__main__":
    app.run(debug=True)
