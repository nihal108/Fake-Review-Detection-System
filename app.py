import streamlit as st
import pickle
import re

# ---- Load Model & Vectorizer ----
with open("fake_review.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

st.title("🔍 Fake Review Analyzer")

user_text = st.text_area("Enter review text here:", height=150)

if st.button("Analyze"):
    if user_text.strip() == "":
        st.warning("⚠️ Please enter some text first.")
    else:
        st.write("⏳ Analyzing...")

        # ---- Clean input same as training ----
        user_text_clean = re.sub(r"http\S+", "", user_text)
        user_text_clean = re.sub(r"[^a-zA-Z ]", "", user_text_clean)
        user_text_clean = user_text_clean.lower().strip()

        if user_text_clean == "":
            st.error("❌ The review contains no valid words after cleaning.")
        else:
            # ✅ Convert to TF-IDF vector
            text_vector = vectorizer.transform([user_text_clean])

            # ✅ Predict using classifier
            prediction = model.predict(text_vector)[0]

            # ✅ Show result
            if str(prediction).lower() in ["fake", "0"]:
                st.error("❌ This review seems to be **FAKE**")
            else:
                st.success("✅ This review seems to be **REAL**")
