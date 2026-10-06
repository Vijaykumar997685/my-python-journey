# 5. Take income and calculate tax:
#     - < 2.5L → No tax
#     - 2.5L–5L → 5%
#     - 5L–10L → 10%
#     - 10L → 20%

income = int(input("enter the income : "))
if income<=250000:
    print("no tax")
elif income>250000 and income<=500000:
    print("5% tax")
elif income>500000 and income<=1000000:
    print("10% tax")
else:
    print("20% tax")