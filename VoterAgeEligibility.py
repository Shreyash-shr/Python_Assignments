# Check if a person is eligible to vote (age ≥ 18).

age = int(input("Enter your age: "))
if age >0 and age < 100:
    if age >= 18:
        print(f"Your age is {age}. And you are eligible for voting.")
    else :
        print(f"Your age is {age}. And you are not eligible for voting.")
else:
    print("Enter Vaild age!")
    