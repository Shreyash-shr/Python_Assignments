# Check if a person is eligible for a driving license (age and eyesight condition).

age = int(input("Enter the age of the person: "))
if age < 18:
    print("The person is not eligible for a driving license due to age.")
else:
    eyesight_condition = input("Enter the eyesight condition (good/bad): ")
    if eyesight_condition == "good":
        print("The person is eligible for a driving license.")
    else:
        print("The person is not eligible for a driving license due to eyesight condition.")