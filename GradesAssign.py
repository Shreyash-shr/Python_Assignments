''' Assign grades based on marks:
a.90-100: A
b.80-89: B
c.70-79: C
d.60-69: D
e.Below 60: F
'''

marks = float(input("Enter your marks: "))
if marks >= 90 and marks <= 100:
    print("Your grade is A.")
elif marks >= 80 and marks < 90:
    print("Your grade is B.")
elif marks >= 70 and marks < 80:
    print("Your grade is C.")
elif marks >= 60 and marks < 70:
    print("Your grade is D.")
else:
    print("Your grade is F.")