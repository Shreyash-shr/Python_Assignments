# Determine the season based on the month number.

month = int(input("Enter the month number (1-12): "))

if month in [10, 11, 12, 1]:
    season = "Winter"
elif month in [2, 3, 4, 5]:
    season = "Summer"
elif month in [6, 7, 8, 9]:
    season = "Monsoon/Rainy"
else:
    season = "Invalid month number"

print(f"The season for month {month} is {season}.")