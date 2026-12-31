# Check if a student passes (minimum 35 marks in each subject).

subject1 = int(input("Enter marks for subject 1: "))
subject2 = int(input("Enter marks for subject 2: "))
subject3 = int(input("Enter marks for subject 3: "))

if subject1 >= 35 and subject2 >= 35 and subject3 >= 35:
    print("The student has passed.")
else:
    print("The student has failed.")