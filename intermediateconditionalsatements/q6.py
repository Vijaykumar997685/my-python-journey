# Take two numbers and check if one is multiple of another.

num1 = int(input("enter the first number : "))
num2 = int(input("enter the second number : "))
if num1%num2==0 and num2%num1==0:
    print( "is divisible ")
else:
    print("not divisible")
    