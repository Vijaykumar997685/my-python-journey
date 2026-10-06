# Take electricity units and calculate bill based on slab.

units=float(input("enter the units : "))
if units<=100:
    print(units*1)
elif units<=200:
    print(units*2)
elif units<=300:
    print(units*3)
else:
    print(units*5)
    