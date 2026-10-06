# Boolean Type in Python

# A Boolean is a data type in Python that represents only two values:

# True
# False

# It is very useful in decision making (like conditions, loops, comparisons).

# a = True
# b = False
# print(a, b)

# Boolean Operations in Python

# There are mainly 3 logical operations:

# 1. AND (and)
# Returns True only if both conditions are True

# x = 5
# print(x > 2 and x < 10)   # True (both conditions are true)
# print(x > 2 and x > 10)   # False (one condition is false)

# NOT (not)
# Reverses the result (True → False, False → True)

# x = 5
# print(not(x > 2))   # False (because x > 2 is True)
# print(not(x < 2))   # True

# a = 10
# b = 5

# print(a == b)   # False
# print(a > b)    # True
# print(a != b)   # True

# age = 20
# has_id = True

# print(age >= 18 and has_id)   # True (eligible)

# username = "admin"
# password = "1234"

# print(username == "admin" and password == "1234")  # True

# : Login system

# username = "admin"
# password = "1234"

# print(username == "admin" and password == "1234")  # True

# Even number check
# num = 8
# print(num % 2 == 0)

num = int(input("Enter number: "))
print(num > 0)