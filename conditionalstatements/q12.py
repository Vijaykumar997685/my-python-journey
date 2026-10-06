# Take exam score and print grade (A, B, C, D, F).

# marks =int(input("enter the marks : "))
# if marks>=80 and marks<=100:
#     print("A")
# elif marks>=70 and marks<=79:
#     print("B")
# elif marks>=60 and marks<=69:
#     print("c")
# elif marks>=50 and marks<=59:
#     print("D")
# elif marks>=35 and marks<=49:
#     print("E")
# elif marks<35 and marks>=0:
#     print("Fail")
# else:
#     print("invalid marks")
    
    
marks = int(input("Enter the marks: "))

if marks > 100 or marks < 0:
    print("Invalid marks")
elif marks >= 80:
    print("Grade A")
elif marks >= 70:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 50:
    print("Grade D")
elif marks >= 35:
    print("Grade F")
else:
    print("Fail")
    