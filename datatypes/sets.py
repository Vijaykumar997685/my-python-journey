# What is a Set in Python?

# A set in Python is a collection of unique elements (no duplicates) and is unordered (no index positions like lists).

# my_set = {1, 2, 3, 4}
# print(my_set)

# -----------------------------------

# Key Features of Sets
# No duplicate values
# Unordered (no indexing)
# Mutable (you can add/remove items)
# Elements must be immutable (no lists inside sets)

# s = {1,11,23,4,13,1,1,1,}
# print(s)
# s.append(50)
# print(s)

# ------------------------------------------------

# # adding the elements
# s={1,2,3}
# s.add(4)
# print(s)


# ---------------------------------------

# Remove Elements

# a={20,30,40}
# a.remove(20) #error if not found
# a.discard(40) #no error if not found
# print(a)

# --------------------------------------------
# # Pop Element (random removal)
# s = {10, 20, 30}
# s.pop()
# print(s)

# -----------------------------------------
# clear set
# s = {10, 20, 30}
# s.clear()
# s.add(10)
# s.add(20)
# s.add(30)
# print(s)

# ---------------------------------------------

# Set Operations (Very Important)

# s={1,7,9,8}
# v={1,2,3,4}
# # #union set
# print(a.union(b)) #//union
# print(a|b)
# #Intersection (Common elements)
# print(a.intersection(b))
# # Difference (A - B)
# print(v.difference(s))

# Symmetric Difference (non-common elements)
# a = {1,2,3}
# b = {3,4,5}
# print(a^b)  #(^ = symetric diffrence)

# # Membership Check
# s= {1,2,3}
# print(1 in s)
# print(4 not in s)
# print(5 in s)

# s = {1, 2, 3}
# for i in s:
#     print(i)

# # remove duplicate elements in list 
# l = [1,1,2,34,4,3,4,3,56,7,7,5,4]
# print(set(l))

# a = 2
# b = "3"
# print(a+int(b)) #type casting/conversion

# Find common elements

# w = {2,3,4,5}
# v = {4,5,6,7}
# print(w & v) # & = common elemnts

num = input("enter number : ").split()
s = set(num)
print(s)
