# Count Vowels
# Write a function that counts the vowels in a string.

def count_vowels(s):
    # Define a set of vowels for easy checking
    vowels = set('aeiouAEIOU')
    # Count the vowels in the string
    return sum(1 for char in s if char in vowels)

word = input("Enter a string to count the vowels in: ")
print(f"The number of vowels in '{word}' is: {count_vowels(word)}")