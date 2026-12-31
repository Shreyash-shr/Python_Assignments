# Check if a character is uppercase or lowercase.

character = input("Enter a character: ")
'''
if character.isupper():
    print(f"{character} is an uppercase letter.")
else:
    print(f"{character} is an lowercase letter.")
'''
if 65 <= ord(character) <= 90:
    print(f"{character} is an uppercase letter.")
else:
    print(f"{character} is an lowercase letter.")
