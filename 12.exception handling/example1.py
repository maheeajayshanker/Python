balance=5000
try:
    withdraw=int(input("enter amount"))
    balance=balance-withdraw
    print( "rebalance:", balance)
except ValueError:
    print("Invalid input. Please enter a numeric value.")
# balance=5000
# withdraw=int(input("enter amount"))
# balance=balance-withdraw
# print( "rebalance:", balance)


