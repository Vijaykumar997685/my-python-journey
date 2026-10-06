# 1. Take a number and print:
#     - "Fizz" if divisible by 3
#     - "Buzz" if divisible by 5
#     - "FizzBuzz" if divisible by both
#     - otherwise print number

num = int(input("enter the number : "))
if num%3==0 and num%5==0:
    print("FizzBUZZ")
elif num%5==0:
    print("Buzz")
elif num%3==0:
    print("Fizz")
else:
    print("not divisible")

