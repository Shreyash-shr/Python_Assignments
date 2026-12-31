# Check whether a year is a leap year.

leap_year = int(input("Enter a Year: "))
"""
# Method 1
if leap_year % 4 == 0:
    if leap_year % 100 == 0:
        if leap_year % 400 == 0:
            print(f"{leap_year} is a leap year.")
        else:
            print(f"{leap_year} is not a leap year.")
    else:
        print(f"{leap_year} is a leap year.")
"""
# Method 2
if leap_year % 4 == 0 and (leap_year % 100 != 0 or leap_year % 400 == 0):
    print(f"{leap_year} is a leap year.")
else:
    print(f"{leap_year} is not a leap year.")
