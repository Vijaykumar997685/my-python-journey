# Take basic salary and calculate bonus based on experience.
salary = int(input("enter the salary : "))
exp = int(input("enter the experience : "))
if exp<3:
    print(salary+100)
elif exp>3 and exp<=5:
    print(salary+1000)
else:
    print(salary+1500)