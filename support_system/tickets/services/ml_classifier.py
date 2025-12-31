import joblib

model = joblib.load("ml/model.joblib")

def predict_category(text):
    prediction = model.predict([text])[0]
    confidence = max(model.predict_proba([text])[0])
    return prediction, round(confidence, 2)
