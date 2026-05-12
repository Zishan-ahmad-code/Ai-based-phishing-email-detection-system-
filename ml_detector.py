import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# 1. Load the data
def train_model():
    data = pd.read_csv('emails.csv')
    
    # 2. Convert text to numbers (Vectorization)
    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(data['text'])
    y = data['label']
    
    # 3. Train the Model (Naive Bayes)
    model = MultinomialNB()
    model.fit(X, y)
    
    return vectorizer, model

def predict_phishing(text, vectorizer, model):
    # Transform input text using the same vectorizer
    text_vectorized = vectorizer.transform([text])
    
    # Predict
    prediction = model.predict(text_vectorized)
    return prediction[0]
