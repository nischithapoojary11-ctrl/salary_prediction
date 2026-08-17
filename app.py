from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model
model = pickle.load(open("salary_model.pkl", "rb"))

# Load encoders
le_education = pickle.load(open("education_encoder.pkl", "rb"))
le_job = pickle.load(open("job_encoder.pkl", "rb"))
le_gender = pickle.load(open("gender_encoder.pkl", "rb"))
le_location = pickle.load(open("location_encoder.pkl", "rb"))

print("✅ Salary Model Loaded Successfully")
print(model)


# Safe encoding
def safe_encode(le, value):

    value = str(value).replace("’", "'").strip()

    if value in le.classes_:
        return le.transform([value])[0]

    return 0


# Home page
@app.route("/")
def home():
    return render_template("home.html")


# About page
@app.route("/about")
def about():
    return render_template("about.html")


# Predict page
@app.route("/predict")
def predict_page():
    return render_template("predict.html")


# Result page
@app.route("/result", methods=["POST"])
def result():

    try:

        education = request.form["education"]
        experience = float(request.form["experience"])
        location = request.form["location"]
        job = request.form["job"]
        age = int(request.form["age"])
        gender = request.form["gender"]

        # Encode inputs
        education = safe_encode(le_education, education)
        job = safe_encode(le_job, job)
        gender = safe_encode(le_gender, gender)
        location = safe_encode(le_location, location)

        # Features
        features = np.array([[
            education,
            experience,
            location,
            job,
            age,
            gender
        ]])

        print("Features:", features)

        # Prediction
        prediction = model.predict(features)[0]

        print("Prediction:", prediction)

        return render_template(
            "predict.html",
            prediction_text=f"Predicted Salary: ₹ {int(prediction):,}"
        )

    except Exception as e:

        print("Error:", e)

        return render_template(
            "predict.html",
            prediction_text="Something went wrong!"
        )


if __name__ == "__main__":
    app.run(debug=True)