# Check if a year is a century leap year.

year = int(input("Enter a year: "))

if year % 100 == 0:
    if year % 400 == 0:
        print(f"{year} is a century leap year.")
    else:
        print(f"{year} is not a century leap year.")
else:
    print(f"{year} is not a century leap year.")    