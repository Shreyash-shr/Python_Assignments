# Calculate discount based on purchase amount.

purchase_amount = float(input("Enter the purchase amount: "))

if purchase_amount < 1000:
    discount = 0
elif purchase_amount < 5000:
    discount = 0.1
else:
    discount = 0.2

final_amount = purchase_amount - (purchase_amount * discount)
print(f"The final amount after discount is: {final_amount}")