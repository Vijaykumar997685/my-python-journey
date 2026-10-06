# 4. Take marks and print:
#     - "Fail" if < 35
#     - "Pass" if 35–59
#     - "First Class" if 60–79
#     - "Distinction" if 80+

marks = int(input("enter the the marks : "))
if marks<=35:
    print("fail")
elif marks>35 and marks<=59:
    print("pass")
elif marks>=60 and marks<=79:
    print("first class")
elif marks>=80 and marks<=100:
    print("distinction")
else:
    print("invalid marks")