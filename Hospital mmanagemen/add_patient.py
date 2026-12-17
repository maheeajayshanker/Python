patients=[]
patient_dict={}
departments={'Cardiology','Neurology'}
patient_info=('ID','Name','Age')

def add_patient():
    n=int(input('Number of patients: '))
    for i in range(n):
        pid=int(input('ID: ')); name=input('Name: '); age=int(input('Age: '))
        patients.append(name); patient_dict[pid]=(name,age)
    print(patients, patient_dict, departments, patient_info)
