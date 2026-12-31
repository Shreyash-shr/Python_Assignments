# Calculate income tax based on income slabs.

income = float(input("Enter your annual income: "))
if income <= 250000:
    tax = 0
elif income <= 500000:
    tax = float(income - 250000) * 0.1
elif income <= 1000000:
    tax = float(25000) + (income - 500000) * 0.2
else:
    tax = float(12500) + (income - 1000000) * 0.3
print("The income tax is:", tax)