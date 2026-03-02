from chatgpt_integration import chat_with_gpt
from joblib import load

# Load your trained model and vectorizer
model = load('depression_model.joblib')
vectorizer = load('vectorizer.joblib')

def analyze_text(text):
    # ML model prediction
    features = vectorizer.transform([text])
    prediction = model.predict(features)[0]

    # ChatGPT interpretation
    gpt_response = chat_with_gpt(f"Text: {text}\nMy model predicted: {prediction}. Provide a brief psychological interpretation.")

    return prediction, gpt_response
