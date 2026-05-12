from flask import Flask, render_template, request, jsonify
from ml_detector import train_model, predict_phishing

app = Flask(__name__)

# Train the model when the server starts
print("Training AI model...")
vectorizer, model = train_model()
print("Model ready!")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    email_text = data.get('text', '')
    
    if not email_text:
        return jsonify({'error': 'No text provided'}), 400
        
    # Use our AI model
    prediction = predict_phishing(email_text, vectorizer, model)
    
    return jsonify({
        'result': prediction,
        'message': 'Phishing Detected!' if prediction == 'phishing' else 'Email is Safe'
    })

if __name__ == '__main__':
    app.run(debug=True)
