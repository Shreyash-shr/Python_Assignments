# Check if a character is a vowel or consonant.
character = input("Enter a character: ").lower()

if character in 'aeiou':
    print(f"{character} is a vowel.")
else:
    print(f"{character} is a consonant.")