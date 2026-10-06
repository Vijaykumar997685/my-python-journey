# 14. Take a number and classify as:
#     - Even positive
#     - Even negative
#     - Odd positive
#     - Odd negative


num = int(input("enter the number : "))
if num>=0 and num%2==0:
    print("even positive")
elif num<0 and num%2==0:
    print("even negative")
elif num>=0 and num%2==1:
    print("odd positive")
elif num<0 and num%2==1:
    print("odd negative")
else:
    print("invalid input")
