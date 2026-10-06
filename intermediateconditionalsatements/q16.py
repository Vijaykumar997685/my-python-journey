# Take a float number and check if it is integer value or decimal.
# if type(number)==int:
#     print("integer")
# elif type(number)==float:
#     print("decimal value")
# else:
#     print("invalid input")
number = float(input("enter the number : "))
if number.is_integer():
    print("int value")
else:
    print("decimal value")