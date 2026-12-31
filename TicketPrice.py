# Determine ticket price based on age category.

age = int(input("Enter the age of the person: "))

if age < 0:
    print("Invalid age.")
elif age < 5:
    price = 0
    print("The ticket is free for children under 5.")
elif age < 18:
    price = 100
    print(f"The ticket price for a child is {price} rupees.")
elif age < 65:
    price = 300
    print(f"The ticket price for an adult is {price} rupees.")
else:
    price = 150
    print(f"The ticket price for a senior citizen is {price} rupees.")