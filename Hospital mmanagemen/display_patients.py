patients=['Rahul','Aman']
patient_dict={101:'Rahul',102:'Aman'}
departments={'ENT','Eye'}
patient_info=('Hospital','ABC')

def display_patients():
    for p in patients: print(p)
    print(patient_dict, departments, patient_info)
