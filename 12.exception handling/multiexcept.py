try:
    num=int(input("Enter a number: "))
    result=10/num
    
except (ZeroDivisionError, ValueError):
    print("invalid input or division by zero ")