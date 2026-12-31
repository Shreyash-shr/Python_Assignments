# FizzBuzz
#Write a function that prints numbers from 1 to 100.
#If divisible by 3, print "Fizz".
#If divisible by 5, print "Buzz".
#If divisible by both, print "FizzBuzz".


def fizz_buzz(num):
    for num in range(1, 101):
        if num % 3 == 0 and num % 5 == 0:
            print("FizzBuzz")
        elif num % 3 == 0:
            print("Fizz")
        elif num % 5 == 0:
            print("Buzz")
        else:
            print(num)

number = int(input("Enter a number to run FizzBuzz up to: "))
fizz_buzz(number)


