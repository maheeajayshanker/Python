doctors={'Cardiology':'Dr Sharma'}
days={'Morning'}
info=('Doctor',)

def check_doctor():
    d=input('Department: ')
    if d in doctors: print(doctors[d])
    else: print('Not Available')
