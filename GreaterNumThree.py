# Find the greatest of three numbers.

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

if num1 > num2:
    if num1 > num3:
        print(f"First number {num1} is greater.")
    else :
        print(f"Third number {num3} is greater.")
else :
    if num2 > num3:
        print(f"Second number {num2} is greater.")
    else : 
        print(f"Third number {num3} is greater.")
