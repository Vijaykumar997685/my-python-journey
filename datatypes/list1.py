lst = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = int(input("Enter element: "))
    lst.append(value)

print("List is:", lst)

# slicing
print("First 3 elements:", lst[:3])