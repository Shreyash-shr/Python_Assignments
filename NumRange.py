# Find whether a number is within a given range.

number = int(input("Enter a number: "))
lower_bound = int(input("Enter the lower bound of the range: "))
upper_bound = int(input("Enter the upper bound of the range: "))

if lower_bound <= number <= upper_bound:
    print("The number is within the given range.")
else:
    print("The number is not within the given range.")
    