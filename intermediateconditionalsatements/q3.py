# Take a number and check if it is divisible by 2 and 3

number = int(input("enter the number : "))
if number%2==0 and number%3==0:
    print(f"{number} is number is divisible by 2 and 3")
else:
    print(f"{number} is not divisible by 2 and 3 ")