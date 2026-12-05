def acc(balance=10000):
    withdrawl=int(input("enter the withdrawl amount :"))
    total=balance-withdrawl
    return total
total=acc(50000)
print(total)