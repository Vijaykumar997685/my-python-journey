# Take salary and experience and classify promotion eligibility.
# promotion = 5years exp and min 50k salary

salary = int(input("enter the salary : "))
exp = int(input("enter the exp : "))
if exp>=5 and salary==50000:
    print("eligible for promotion")
else:
    print("not eligible for promotion")