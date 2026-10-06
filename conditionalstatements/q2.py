# num = int(input("enter the number : "))
# if num > 0:
#     print("+ve",num)
# elif num < 0:
#     print("-ve",num)
# else:
#     print("==0",num)

# examples

amount = int(input("enter the amount : "))

if amount>=5000:
    print("ur discounted amount will be :")
    print("enter the mode of payments : ")
    mode = input("A-cash B-card C-upi ")
    if mode=="C":
        print("u are eligible for dicount")
    elif mode=="A" and mode=="B":
        print("u are not eligible")
    else:
        print("invalid input")
    
elif amount<5000 and amount>0:
    print("shop more to get discount ")
else:
    print("do shopping first to get discount")