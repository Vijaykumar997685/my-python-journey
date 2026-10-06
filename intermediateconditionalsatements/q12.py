# Take day number (1–7) and print weekday name.

day_no = int(input("enter the day no : "))
if day_no==0:
    print("sunday")
elif day_no==1:
    print("monday")
elif day_no==2:
    print("tuesday")
elif day_no==3:
    print("wednesday")
elif day_no==4:
    print("thursday")
elif day_no==5:
    print("friday")
elif day_no==6:
    print("saturay")
else:
    print("invalid day_no")