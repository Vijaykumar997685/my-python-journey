# 7. Take three sides and check:
#     - Equilateral
#     - Isosceles
#     - Scalene triangle

a = int(input("enter the side a : "))
b = int(input("enter the side b : "))
c = int(input("enter the side c : "))

if a==b==c:
    print("equalatral triangle")
elif a==b or b==c or c==a:
    print("isoscales triangle")
else: #a!=b and b!=c and c!=a
    print("scalene triangle")