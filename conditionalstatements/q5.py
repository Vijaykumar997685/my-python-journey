# 5. Take temperature and print:
#     - "Cold" if < 15
#     - "Warm" if 15–30
#     - "Hot" if > 30

temp = int(input("enter the the temperature : "))
if temp<15:
    print("cold")
elif temp>15 and temp<=30:
    print("warm")
elif temp>30:
    print("Hot")
else:
    print("invalid input")