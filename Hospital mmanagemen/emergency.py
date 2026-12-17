patients=['Rahul']
patient_dict={'Rahul':'Critical'}
ward={'ICU'}
info=('Emergency',)

def emergency():
    status=input('Status: ')
    if status=='Critical': print('Send ICU')
    else: print('General Ward')
