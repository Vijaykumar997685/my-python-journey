# 14. Take username and check:
#     - "admin" → Admin Access
#     - "guest" → Guest Access
#     - otherwise → Invalid User

# username = str(input("enter the username : ")).strip()
# if username=="admin":
#     print("Admin access")
# elif username=="guest":
#     print("Guest access")
# elif username != "admin" and username!="guest":
#     print("invalid user")
# else:
#     print("no user found")
    
username = input("Enter the username: ").strip()

if username == "admin":
    print("Admin access")
elif username == "guest":
    print("Guest access")
else:
    print("Invalid user")