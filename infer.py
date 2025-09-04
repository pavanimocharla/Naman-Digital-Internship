import joblib

# Load the trained model and vectorizer
model = joblib.load("fake_news_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

def predict(text):
    # Convert text into TF-IDF features
    text_tfidf = vectorizer.transform([text])
    prediction = model.predict(text_tfidf)[0]
    return "Real News" if prediction == 1 else "Fake News"

# Example usage
if __name__ == "__main__":
    while True:
        text = input("\nEnter news text (or type 'quit' to exit): ")
        if text.lower() == "quit":
            break
        print("Prediction:", predict(text))
