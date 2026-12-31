# Create a login system with username and password validation.
#import getpass
# User Registeration
print("User Registration")
username = input("Enter username: ")
password = input("Enter password: ")


# User Login
print("User Login")
login_username = input("Enter username: ")
login_password = input("Enter password: ")

# Validate username and password
if login_username == username and login_password == password:
    print("Login successful!")
else:
    print("Invalid username or password.")