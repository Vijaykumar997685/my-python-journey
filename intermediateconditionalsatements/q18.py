# Take two numbers and check if they form a right triangle (Pythagoras).

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a>=b and a>=c:
    largest=a
    x,y = b,c
elif b>=c and b>=a:
    largest=b
    x,y = a,c
else:
    largest=c
    x,y = a,b

if (x**2)+(y**2)==largest**2:
    print("right angled triangle")
else:
    print("not right angle triangle")