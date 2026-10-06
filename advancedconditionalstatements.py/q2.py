# Take age and gender and check special ticket discount eligibility.

age = int(input("enter the age : "))
gender = input("enter the male or female : ")

if age<=5:
    print("free ticket")
elif gender=="female":
    print("eligible for special discount   ")
elif age>=50:
    print("special discount")
else: 
    print("not eligible for special discount ")
