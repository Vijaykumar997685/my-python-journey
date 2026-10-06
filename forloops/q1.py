# 1.	Print numbers from 1 to 5 using a for loop?

# for i in range(6):
#     print(i)


# 2.	Calculate the sum of numbers from 1 to 10 using a for loop ?

# sum = 0
# for i in range(1,11):
#     sum+=i
# print(sum)

# 3.	Print even numbers from 1 to 10 using a for loop

# for i in range(2,11,2):
#     print(i)

# 4.	Calculate the factorial of a number using a for loop?

# n=int(input("enter the number"))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(f'factorial of {n} is {fact}')

# 5.	Print elements of a list using a for loop ?

# l=[10,20,30,40,50,60,70,80,90,100]
# for i in l:
#     print(i)
    
# print  table using for loop

# n = int(input("enter num: "))
# for i in range(1,11,1):
#     print(n,"X",i,"=",n*i)


n = int(input("enter the number : "))
j = int(input("enter the second number : "))
for i in range(1,11,1):
    print(n,"X",i,"=",n*i,"and",j,"X",i,"=",j*i)