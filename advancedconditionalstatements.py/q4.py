# Take two numbers and check if both are positive, both negative, or mixed.

num1 = int(input("enter the num1 : "))
num2 = int(input("enter the num2 : "))
if num1>0 and num2>0:
    print("both are positive")
elif num1<0 and num2<0:
    print("bot are negative")
else:
    print("mixed")
    