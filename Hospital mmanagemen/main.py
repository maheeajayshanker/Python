files=['add_patient.py','display_patients.py','update_patient.py','discharge_patient.py','check_doctor.py','bill.py','emergency.py','search_patient.py','medicine.py','report.py']
for file in files:
    with open(file,'r') as f:
        print('---',file,'---')
        print(f.read())
with open('add_patient.py','r') as f:
    print(f.readlines())
