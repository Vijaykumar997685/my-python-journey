# A dictionary in Python is a built-in data type used to store data in key–value pairs.

# 👉 Think of it like a real dictionary:

# word = key
# meaning = value


# # Accessing Elements

# # You can access values using keys.
# print(student.get("id"))
# print(student.get("name"))

# # Difference:

# # [] → gives error if key not found
# # .get() → returns None (safe)

# # Adding Elements
# student["college"]="jntu"
# # print(student)
# # # updating elements
# # student["age"]=24
# # print(student)
student = {
    "name":"vijay",
    "age":23,
    "course":"pfs",
    "place":"jntu"
}
# print(student)
# student.pop("place")
# del student["age"]
# # student.clear()
# print(student)
# # Dictionary Operations
# print(len(student))
# print(student.keys()) #all keys
# print(student.values()) #all values
# print(student.items()) #key-value pairs


# for key in student:
# #     print(key, student[key])
    
# for key, value in student.items():
#     print(key, value)
# # Checking Key Exists
# if "id" in student:
#     print("key exist")

# # Copy Dictionary
# new_student = student.copy()
# print(new_student)

# students={
#     "d1":{"name":"vijay","gender":"male"},
#     "d2":{"name":"swetha","gender":"female"}
# }
# print(students["d1"]["name"])

name = input("enter the name : ")
age = int(input("enter the age :"))

student = {
    "name" : name,
    "age" : age
}

print("dictionary",student)