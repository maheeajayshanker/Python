# def add(a, b):
#     a=int(input("enter the first number :"))
#     b=int(input("enter the second number :"))
#     return a + b
# sum=add(0,0)

# def subtract(c,d):
#     c=int(input("enter the third number :"))
#     d=int(input("enter the fourth number :"))
#     return c - d
# sub=subtract(0,0)
# print("addition is :",sum,"and subtraction is :",sub)


# def address():
#     street=input("enter the street name :")
#     city=input("enter the city name :")
#     return street + " " + city
# def contact():
#     phone=input("enter the phone number :")
#     email=input("enter the email address :")
#     return phone + " " + email
# print("address is :",address(),"and contact is :",contact())


def items():
    item1=int(input("enter the prize:"))
    return item1
def balance(size):
    total=items()*size
    return total
total=balance(5)
print(total)
    