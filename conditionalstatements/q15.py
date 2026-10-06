# Take password and check if it matches "python123".

pwd = input("enter the password : ")
if pwd=="python123":
    print(f"{pwd} password matches")
    print("access granted")
else:
    print(f"{pwd} no match found")