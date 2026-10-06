# Take a number and check if it is 1-digit, 2-digit, or 3-digit.

num = int(input("enter the number : "))
if num<=9 and num>=-9:
    print("one digit")
elif num<=99 and num>=-99:
    print("two digits")
elif num>=100 and num>-999:
    print("three digits")
else:
    print("invalid number") 