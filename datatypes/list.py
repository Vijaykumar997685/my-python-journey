# List in Python (Simple Explanation)

# A list in Python is a collection of items stored in a single variable.
# It can store multiple values, and those values can be of different data types.

# 👉 Lists are:

# Ordered (items have index positions)
# Changeable (mutable)
# Allow duplicate values

# creating a list
# my_list = [10, 20, 30, 40]
# print(my_list)

# mixed_list = [10, "hello", 3.5, True]
# print(mixed_list)

# # Slicing Lists
# nums = [1, 2, 3, 4, 5, 6]

# print(nums[1:4])    # [2, 3, 4]
# print(nums[:3])     # [1, 2, 3]
# print(nums[::2])    # [1, 3, 5]

# # Slicing Lists
# nums = [1, 2, 3, 4, 5, 6]

# print(nums[1:4])    # [2, 3, 4]
# print(nums[:3])     # [1, 2, 3]
# print(nums[::2])    # [1, 3, 5]


# -----------List Operations------------------

# # Concatenation (Joining Lists)
# a = [1, 2]
# b = [3, 4]

# print(a + b)   # [1, 2, 3, 4]

# # Repetition
# a = [1, 2]

# print(a * 3)   # [1, 2, 1, 2, 1, 2]

# # Membership (in / not in)
# nums = [10, 20, 30]

# print(20 in nums)     # True
# print(50 not in nums) # True

# ------------Important List Methods-------------------
# # 1. append() – Add element at end
# lst = [1, 2, 3]
# lst.append(4)

# print(lst)   # [1, 2, 3, 4]

# insert() – Add at specific position

# l=[1,2,3,4,6]
# l.insert(0,100)
# l.insert(1,200)
# print(l)


# remove() – Remove specific value
# lst = [1, 2, 3, 2]
# lst.remove(2)
# lst.remove(2)
# print(lst)   # [1, 3, 2]

# # pop() – Remove by index
# lst = [10, 20, 30]
# lst.pop()

# print(lst)
# print(lst)# [10, 20]

# # sort() – Sort list
# lst = [5, 2, 8, 1]
# lst.sort()

# print(lst)   # [1, 2, 5, 8]

# reverse() – Reverse list
# lst.reverse()

# print(lst)   # [3, 2, 1]

# len() – Length of list

# lst = [1, 2, 3]
# print(len(lst))

# # create list
# numbers = [10, 20, 30, 40]

# # add element
# numbers.append(50)

# # remove element
# numbers.remove(20)

# # print list
# print("Final list:", numbers)

# # check membership
# print(30 in numbers)