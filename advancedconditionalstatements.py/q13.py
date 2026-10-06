# Take product price and customer type (regular/premium) and calculate discount.

p_price=float(input("enter product price : "))
c_type=str(input("enter customer type (regular/premium)")).lower()
if c_type=="regular":
    print("dicounted price : ",p_price - (p_price*0.1))
elif c_type=="premium":
    print("dicounted price : ",p_price-  (p_price*-0.2))
else:
    print("no discount")
