# AI-Based Phishing Email Detection System 🚀

A futuristic web application that uses Machine Learning to detect phishing emails.

## 🌟 Features
- **Futuristic UI**: Cyberpunk-themed web interface with neon effects and scanning animations.
- **AI-Powered**: Uses Scikit-Learn (Naive Bayes) to learn from patterns in email text.
- **Beginner Friendly**: Clean, modular code structure.

## 📁 Project Structure
- `app.py`: The Flask web server (Backend).
- `ml_detector.py`: Machine Learning logic (Training & Prediction).
- `emails.csv`: The dataset used to train the AI.
- `templates/index.html`: The futuristic web interface (Frontend).
- `requirements.txt`: List of necessary Python libraries.

## 🛠️ How to Run

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the Web App**:
   ```bash
   python app.py
   ```

3. **Open in Browser**:
   Visit `http://127.0.0.1:5000` in your web browser.

## 🧪 How it Works
The system uses a **Naive Bayes** classifier. It first "learns" from the examples in `emails.csv` by converting text into numerical vectors. When you paste a new email, it calculates the probability of it being "Phishing" vs "Safe" based on its training.

---
*Created with 🦾 for a future AI engineer.*
