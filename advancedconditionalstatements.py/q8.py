# Take a number and check Armstrong number (3-digit).

n = (input("enter the number : "))
if n==n.reverse():
    print("armstrong number")
else:
    print("not armstrong")