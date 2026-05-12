from detector import is_phishing

def main():
    print("--- AI-Based Phishing Email Detection System (Basic Version) ---")
    print("Type 'exit' to quit the program.\n")
    
    while True:
        # Get user input
        email_content = input("Enter the email content to analyze: ")
        
        # Check if the user wants to exit
        if email_content.lower() == 'exit':
            print("Goodbye!")
            break
            
        # Analyze the email
        result = is_phishing(email_content)
        
        # Display the result
        if result:
            print("\nResult: [!] PHISHING DETECTED")
            print("Warning: This email looks suspicious. Do not click any links.\n")
        else:
            print("\nResult: [✓] SAFE")
            print("This email seems safe based on our current rules.\n")

if __name__ == "__main__":
    main()
