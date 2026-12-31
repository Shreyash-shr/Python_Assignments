# Count Even Numbers
# Write a function that takes a list and returns how many even numbers it contains.
# Example:
# count_even([1, 2, 3, 4, 6])
# Output: 3

def count_even(numbers):
    count = 0
    for num in numbers:
        if num % 2 == 0:
            count += 1
    return count

numbers = [1, 2, 3, 4, 6]
result = count_even(numbers)
print("The number of even numbers in the list is:", result)