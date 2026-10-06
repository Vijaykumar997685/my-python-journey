# Take two numbers and print which one is greater or if equal.

num1 = int(input("enter the num1 : "))
num2 = int(input("enter the num2 : "))
if num1>num2:
    print(f"{num1} num1 is greater ")
elif num1<num2:
    print(f"{num2} num2 is greater ")
elif num1==num2:
    print(f"num1:{num1} is equal to num2:{num2} ")
else:
    print("invalid input")
 