# Take age and check insurance premium category.

age = int(input("enter the age : "))
if age<=18:
    print("no premium")
elif age>=19 and age<=40:
    print("silver catogory")
elif age>=41 and age<=60:
    print("gold cotogory")
else: #age>=61 and age<=100:
    print("platinum premium")