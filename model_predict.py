import joblib

model = joblib.load("fake_review_detector.pkl")

while True:
    text = input("\nEnter a review (or type 'exit'): ")
    if text.lower() == "exit":
        break

    pred = model.predict([text])[0]

    try:
        prob = model.predict_proba([text])[0][1]
    except:
        prob = None

    if pred == 1:
        print("✅ Genuine Review", f"(confidence: {prob:.2f})" if prob else "")
    else:
        print("❌ Fake Review", f"(confidence: {prob:.2f})" if prob else "")
