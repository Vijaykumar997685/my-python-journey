# 4. Take number and print:
#     - "Small" if < 10
#     - "Medium" if 10–100
#     - "Large" if > 100

value = int(input("enter the value : "))
if value<=10:
    print("small")
elif value<=100 and value>10:
    print("medium")
else:
    print("Large")