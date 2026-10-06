# logical operators

# And(operator) = Returns True only if both conditions are True

# age = int(input("enter the age : "))
# result = True
# if age >= 18 and result:
#     print("allow to enter")
# else:
#     ("dont allow")

# -------OR OPERATOR---------
# Returns True if at least one condition is True

# STUDENT_ID = True
# COPOUN_CODE = False

# if STUDENT_ID or COPOUN_CODE:
#     print("discount offer")
# else:
#     print("retail price")


# ---------not operator--------
# Reverses the condition (True → False, False → True)

# login_status = False
# if not login_status:
#     print("please login")
# else: 
#     print("welcome")

# --------examples programs of logical opearators---------

# age = int(input('enter the age of Shwetha : '))
# licensce_status = str(input('enter the licensce_status yes or no : '))

# if age>=18 and licensce_status=='yes':
#     print("shwetha can drive")
# else:
#     print("shwetha u cannot drive")

# # -----------------------------------
# marks = 85
# if  not marks>=85:
#     print("grade A")
# else:
#     print("grade b")


# -----------------------------------

# username = str(input("enter the username : "))
# password = str(input("enter the password : "))

# if username=="srivalli" and password=="jalireddy":
#     print("login seccessful")
# else:
#     print("login failed")

# -----------------------------------------------
username = input("enter the username : ")
password = input("enter the password : ")
is_blocked = False

if (username == "admin" or username == "user") and password == "1234" and not is_blocked:
    print("login succesfull")
elif is_blocked:
    print("account is blocked")
else:
    print("invalid username / password")

     

