# 5. Take number and check if it lies in:
#     - 0–50
#     - 51–100
#     - 101–200
#     - above 200

num = int(input("enter the number : "))
if num<=50 and num>=0:
    print("number lies between 0-50")
elif num>=51 and num<=100:
    print("number lies between 51-100")
elif num>=101 and num<=200:
    print("number lies between 101-200")
else:
    print("above 200")
