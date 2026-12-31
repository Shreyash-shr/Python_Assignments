# Largest of Two Numbers
# Write a function largest(a, b) that returns the larger number.

def largest(a, b):
    if a > b:
        return a
    else:
        return b

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
result = largest(num1, num2)
print("The largest number is:", result)