# 6. Take character input and check:
#     - uppercase
#     - lowercase
#     - digit
#     - special character

ch = input("enter the character : ")
if ch.isupper():
    print("uppercase")
elif ch.islower():
    print("lowercase")
elif ch.isdigit():
    print("digit")
else:
    print("special character")
    