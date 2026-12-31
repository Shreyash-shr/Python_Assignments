# Even or Odd Function
# Write a function is_even(n) that returns "Even" if the number is even, otherwise "Odd".

def is_even(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"
    
# Test the function
number = int(input("Enter a number: "))
result = is_even(number)
print(f"The number {number} is {result}.")
