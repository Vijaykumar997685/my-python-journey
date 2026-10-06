# Take two strings and check if they are equal ignoring case.
s1 = input("enter the first string : ")
s2 = input("enter the second string : ")
if s1.casefold() == s2.casefold():
    print("equal")
else:
    print("not equal")