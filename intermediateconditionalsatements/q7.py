# 7. Take a string and check:
#     - If length < 5 → Short
#     - 5–10 → Medium
#     - 10 → Long

s = str(input("enter the string : ")).strip()
if len(s)<5:
    print("short")
elif len(s)<=10:
    print("medium")
else:
    print("long")
    