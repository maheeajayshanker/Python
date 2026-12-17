patients=['Rahul','Aman','Priya']
patient_dict={101:'Rahul'}
departments={'ICU'}
patient_info=('Discharge',)

def discharge_patient():
    while len(patients)>2: patients.pop()
    print(patients,patient_dict,departments,patient_info)
