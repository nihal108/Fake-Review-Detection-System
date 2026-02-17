from flask import Flask, render_template, request
import pandas as pd
import pickle

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

 
data = pd.read_csv("sample_dataset.csv")

 
model = pickle.load(open("Fake_review.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

@app.route('/')
def index():
    return render_template('index.html')

@app.route("/predict", methods=["POST"])
def predict():
    user_review = request.form.get("review_text").strip()

    # Convert text review to vector
    review_vector = vectorizer.transform([user_review])

    # Predict sentiment (0 or 1)
    prediction = model.predict(review_vector)[0]
 
    result = "Positive Review 😊" if prediction == 1 else "Negative Review 😞"

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)
