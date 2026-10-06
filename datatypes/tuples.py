# What is a Tuple in Python?

# A tuple is a collection of items that is:

# ✅ Ordered
# ✅ Immutable (cannot be changed after creation)
# ✅ Allows duplicate values

# 👉 Defined using parentheses ()

# t = (1,2,3,4,1)
# print(t)

# Characteristics of Tuples
# Faster than lists
# Cannot add/remove/update elements
# Can store different data types

# my = (1,"vijay",1.23,True,)

# Accessing Elements

# 👉 Using index (same as lists)

# t = (10, 20, 30, 40)

# print(t[0])   # 10
# print(t[-1])  # 40

# Tuple Operations
# 1. 🔸 Concatenation (+)

# o = (1,2,3,4)
# p = (3,5,7,9)
# result = o+p
# print(result)
# print(type(result))


# --------------------------------------------
# Repetition (*)
# r = (1,3)
# print(r*3)
 
# ----------------------------------------------
# Membership (in / not in)

# t = (10, 20, 30)

# print(20 in t)      # True
# print(50 not in t)  # True

# ------------------------------------------
# Length (len)

# l=(1,2,1.2,"vijay",True)
# print(len(l))

# -------------------------------------------------
# Slicing
# t = (10, 20, 30, 40, 50, 60)

# print(t[1:4])   # (20, 30, 40)

# print(t[0:5:2])
# print(t[::2])
# print(t[-1:-5:-2])

# ----------------------------------------
# reverse tuple

# t = (10, 20, 30, 40, 50, 60)
# print(t[::-2])
# print(t[1:4])
# print(t.count(20))
# print(t[4])

# ----------------------------------------------
# x = tuple(map(int,input("enter the number : ").split()))
# print(x)
# print(x[1:4])
# print(x[0:5])
# print(x[::2])

# # ---------------------------------------------
# Print:

# (10, 15, 20)
# (30, 25, 20, 15, 10, 5)
# (5, 15, 25)

# t = (5,10,15,20,25,30)
# print(t[1:4]) 
# print(t[::-1])
# print(t[::2])

