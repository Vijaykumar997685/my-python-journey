# Take balance and withdrawal amount. Check if transaction is allowed.

bal = int(input("enter the available balance : "))
wdr = int(input("enter the withdraw amount : "))
if bal>=wdr:
    print("transaction is allowed")
else:
    print("transaction is not allowed")