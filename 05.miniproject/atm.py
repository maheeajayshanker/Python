## ATM
##Step 1
acc_type=input("Enter Acc Type:")
bal=float(input("Balance:"))
tranc_type=input("Transaction Type deposit/withdraw:")
# Step 2
if acc_type=="saving":
    print("Account Type:",acc_type)
    ##Step 3
    print("Balance:",bal)
    if bal>=1000:
        if tranc_type=="deposit":
            print("Transcation Type:",tranc_type)
            amount=float(input("Enter deposit amount:"))
            print("Deposit Amount:",amount)
            if amount>0:
                bal+=amount
                print("Current Balance:",bal)
            else:
                print("amount must +ve for deposit")
        elif tranc_type=="withdraw":
            print("Transcation Type:",tranc_type)
            amount=float(input("Enter withdraw amount:"))
            print("Withdraw Amount:",amount)
            convience_fee=0
            if amount>=20000:
                convience_fee=100
            if amount>0 and amount<=bal:
                bal_withdraw=bal-(amount+convience_fee)
                if bal_withdraw<1000:
                        print("Transcation Cancelled")
                else:
                    bal=bal_withdraw
                print("convience fee:",convience_fee)
                print("Current Balance:",bal)

            else:
                print("amount must +ve for withdraw or insuuficient balance")
    else:
        print("Minimum balance of 1000 rs must be maintained in saving account")
elif acc_type=="current":
    print("Account Type:",acc_type)
    if bal>=5000:
        print("Balance:",bal)
        if tranc_type=="deposit":
            print("Transcation Type:",tranc_type)
            amount=float(input("Enter deposit amount:"))
            print("Deposit Amount:",amount)
            if amount>0:
                bal+=amount
                print("Current Balance:",bal)
            else:
                print("amount must +ve for deposit")
        elif tranc_type=="withdraw":
            print("Transcation Type:",tranc_type)
            amount=float(input("Enter withdraw amount:"))
            print("Withdraw Amount:",amount)
            convience_fee=0
            if amount>=20000:
                    convience_fee=100
            if amount>0 and amount<=bal:
                   bal_withdraw=bal-(amount+convience_fee)
                   if bal_withdraw<1000:
                             print("Transcation Cancelled")
                   else:
                            bal=bal_withdraw
                   print("convience fee:",convience_fee)
                   print("Current Balance:",bal)
                
            else:
                print("amount must +ve for withdraw or insuuficient balance")
    else:
        print("Minimum balance of 5000 rs must be maintained in current account")