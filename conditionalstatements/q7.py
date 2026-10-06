# Take a number and check if it is divisible by 3, 5, or both.

num = int(input("enter the number : "))
if num%3==0 and num%5==0:
    print(f"number {num} is divisible by 3,5")
else:
    print(f"the number is not divisible by 3,5")