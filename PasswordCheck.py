# Check whether a password meets minimum conditions (length, digits, etc.).
def check_password(password):
    # Check length
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    
    # Check for digits
    if not any(char.isdigit() for char in password):
        return False, "Password must contain at least one digit."
    
    # Check for uppercase letters
    if not any(char.isupper() for char in password):
        return False, "Password must contain at least one uppercase letter."
    
    # Check for lowercase letters
    if not any(char.islower() for char in password):
        return False, "Password must contain at least one lowercase letter."
    
    # Check for special characters
    special_characters = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"
    if not any(char in special_characters for char in password):
        return False, "Password must contain at least one special character."
    
    return True, "Password is valid."

# Get user input for password
user_password = input("Enter a password to check: ")
is_valid, message = check_password(user_password)
print(is_valid,"! ",message)
