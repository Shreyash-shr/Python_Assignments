# Find the largest among four numbers.

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))
num4 = float(input("Enter the fourth number: "))

'''
if num1 >= num2 and num1 >= num3 and num1 >= num4:
    print("The largest number is:", num1)
elif num2 >= num3 and num2 >= num4:
    print("The largest number is:", num2)
elif num3 >= num4:
    print("The largest number is:", num3)
else:
    print("The largest number is:", num4)
'''

if num1 > num2:
    if num1 > num3:
        if num1 > num4:
            print("The largest number is:", num1)
        else:
            print("The largest number is:", num4)
    else:
        if num3 > num4:
            print("The largest number is:", num3)
        else:
            print("The largest number is:", num4)
else: 
    if num2 > num3:
        if num2 > num4:
            print("The largest number is:", num2)
        else:
            print("The largest number is:", num4)
    else:
        if num3 > num4:
            print("The largest number is:", num3)
        else:
            print("The largest number is:", num4)