# Find Maximum
# Without using max(), write a function that returns the largest number in a list.

def find_max(numbers):
    if not numbers:
        return None
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
max_number = find_max(numbers)
print("The largest number in the list is:", max_number)
