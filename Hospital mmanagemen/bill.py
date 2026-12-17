charges=[1000,500]
bill_dict={'Room':2000}
bill_set={'Cash','UPI'}
bill_tuple=('Bill',)

def bill():
    total=sum(charges)
    if total>1000: print(total)
    else: print('Minimum bill')
