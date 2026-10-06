# 3. Take age and print:
#     - "Child" if age < 13
#     - "Teen" if age 13–19
#     - "Adult" otherwise


age = int(input("enter the age : "))
if age<=13:
    print("child")
elif age>13 and age<=19:
    print("teenage")
else:
    print("Adult")