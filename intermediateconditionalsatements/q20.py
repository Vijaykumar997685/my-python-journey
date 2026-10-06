# Take login attempts and print warning after 3 attempts.
correct_pwd="1234"

p1 = input("enter the password : ")
if p1==correct_pwd:
    print("login success")
else:
    print("login failed")
    
    p2 = input("enter the password : ")
    if p2==correct_pwd:
        print("login success")
    else:
        print("login failed")
        
        p3 = input("enter the password : ")
        if p3==correct_pwd:
            print("login success")
        else:
            print("login failed... to many attempts")
    

