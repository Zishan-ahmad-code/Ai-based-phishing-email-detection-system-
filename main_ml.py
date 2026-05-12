from ml_detector import train_model, predict_phishing

def main():
    print("--- AI-Based Phishing Email Detection (ML Version) ---")
    print("Training model... please wait.")
    
    try:
        # Train the model once when the program starts
        vectorizer, model = train_model()
        print("Model trained successfully!\n")
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure you have installed 'pandas' and 'scikit-learn'.")
        return

    while True:
        email_content = input("Enter email text to check (or 'exit'): ")
        
        if email_content.lower() == 'exit':
            break
            
        # Use AI to predict
        result = predict_phishing(email_content, vectorizer, model)
        
        if result == 'phishing':
            print("\nResult: [!] AI thinks this is PHISHING\n")
        else:
            print("\nResult: [✓] AI thinks this is SAFE\n")

if __name__ == "__main__":
    main()
