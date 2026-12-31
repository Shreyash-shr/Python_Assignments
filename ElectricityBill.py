# Calculate electricity bill using slab rates.

units = int(input("Enter the number of units consumed: "))
if units <= 100:
    bill = float(units * 4.4)
elif units <= 200:
    bill = float (100 * 4.4 + (units - 100) * 5)
else:
    bill = float (100 * 4.4 + 100 * 5 + (units - 200) * 10)
print("The electricity bill is:", bill)