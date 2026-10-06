# r=range(10,0,-1)
# print(list(r))

# a="python"
# print(a[0:4])

# for i in range(1,11,1):
#     print(i)

# for i in l:
# #     print(i,end=" ")
# # print("end of the loop")
# l= [10,20,30,40,50,60,70,80,90,100]
# for i in range(len(l)):
#     print(i,l[i])


# r = range(1,11,-1)
# print(r)
# i=iter(r)

# print(next(r))

# for i in range(1,6,1):
#     if i == 3:
#         continue
#     print(i)



# --- here else block will be executed when the for loop compleates normaly
# for i in range(1,10,1):
#     if i == 5:
#         break
#     print(i)
    
# write a program which a user id is present in registers ids or not. If present then print output as user id is found otherwise not found
# 
# 
# # for else

# for i in range(1,11,1):
#     print(i)
# else:
#     print("i am else block")


# for i in range(1,11,1):
#     if i==4:
#         break
#     print(i)
# else:
#     print("i am else block")



# uid = int(input("enter the search id: "))
rid = [101,102,103,104,105,106]
uid = 102

for id in rid:
    if id == uid:
        print("search id is found")
        break
else:
    print("search id is not found")

# register_id = [101,102,103,104,105]
# user_id = 103

# for id in register_id:
#     if id == user_id:
#         print("User ID is found")
#         break
# else:
#     print("User ID is not found")