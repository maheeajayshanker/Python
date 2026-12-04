## Step 1
cart_amount=float(input("Cart Amount:"))
cust_type=input("Premium/Normal:")
## Step 2
if cust_type=="premium":
    if cart_amount>=5000:
        discount=.20
        discount_amount=cart_amount*discount
    elif cart_amount>=1000:
        discount=.10
        discount_amount=cart_amount*discount
    elif cart_amount>0:
        discount=.05
        discount_amount=cart_amount*discount
elif cust_type=="normal":
    if cart_amount>=5000:
        discount=.10
        discount_amount=cart_amount*discount
    elif cart_amount>=1000:
        discount=.05
        discount_amount=cart_amount*discount
    elif cart_amount>0:
        discount=0
        discount_amount=cart_amount*discount
## Step 3
final_amount=cart_amount-discount_amount
if final_amount>=10000:
    delivery_charges=0
else:
    delivery_charges=100
## Step 4
total_amount=final_amount+delivery_charges
print("Cart value:",cart_amount)
print("Discount:",discount_amount)
print("Delivery Charge:",delivery_charges)
print("Payble amount:",total_amount)