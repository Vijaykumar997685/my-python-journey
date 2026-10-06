# Take two numbers and check if they are both even, both odd, or mixed.

hour = int(input("enter hour 0-23 : "))
if hour>=5 and hour<=12:
    print("morning")
elif hour>12 and hour<=17:
    print("afternoon")
elif hour>=18 and hour<=21:
    print("evining")
elif (hour>21 and hour<23) or (hour<=5 and hour>=0):
    print("night") 
else:
    print("invalid time")
