import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, f1_score, accuracy_score
import joblib

# Load dataset
df = pd.read_csv("fake reviews dataset.csv")

# Convert labels: CG = Fake (0), OR = Genuine (1)
df['label'] = df['label'].map({'CG': 0, 'OR': 1})

X = df['text_']
y = df['label']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# TF-IDF + Linear SVM (with probability calibration)
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        stop_words='english',
        ngram_range=(1,2),   # word bi-grams
        min_df=5,
        max_df=0.9,
        sublinear_tf=True
    )),
    ("clf", CalibratedClassifierCV(LinearSVC(C=1, class_weight='balanced'), cv=3))
])

# Train
print("Training model...")
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("F1 Score:", f1_score(y_test, y_pred))
print("Accuracy", accuracy_score(y_test, y_pred))

# Save model
joblib.dump(model, "fake_review_detector.pkl")
print("\nModel saved as fake_review_detector.pkl")
