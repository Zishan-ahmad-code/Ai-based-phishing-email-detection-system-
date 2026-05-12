def is_phishing(email_text):
    """
    Simple rule-based phishing detection logic.
    Returns True if suspicious patterns are found, False otherwise.
    """
    # Convert text to lowercase to make search case-insensitive
    email_text = email_text.lower()
    
    # List of common phishing keywords
    suspicious_keywords = [
        "urgent", "action required", "account suspended", "verify your account",
        "login immediately", "click here", "password reset", "winner",
        "lottery", "bank", "security alert", "official update"
    ]
    
    # List of suspicious link patterns (simplified)
    suspicious_patterns = [
        "http://", "bit.ly", "tinyurl.com", ".xyz", ".top"
    ]
    
    # Check for keywords
    for keyword in suspicious_keywords:
        if keyword in email_text:
            return True
            
    # Check for suspicious link patterns
    for pattern in suspicious_patterns:
        if pattern in email_text:
            return True
            
    # If no suspicious patterns found, consider it safe
    return False
