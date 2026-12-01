from modules.patients import (
    Patient,
    GeneralPatient,
    EmergencyPatient,
    InsurancePatient,
    CorporatePatient
)
# ------------
hospital = []
def firstdisplay():
    print("\n1. Register Patient")
    print("2. Generate Patient Bill")
    print("3. View Patient Bill")
    print("4. Exit\n")

def seconddisplay():
    print("\n1. General Patient")
    print("2. Emergency Patient")
    print("3. Insurance Patient")
    print("4. Corporate Patient\n")

def main_menu():
    while True:
        print("========================================")
        print(" HOSPITAL MANAGEMENT SYSTEM")
        print("========================================")
        
        firstdisplay()

        ch = int(input("Enter your choice :"))
        match ch:
            case 1:
                patient_id = input("Enter the patient id :")
                patient_name = input("Enter your patient name :")
                patient_age = input("Enter the patient age:")

                seconddisplay()
                pat_type = int(input("Enter patient type:"))
                match pat_type:
                    case 1:
                        no_of_days = int(input("Enter no of days :"))
                        med_charge = int(input("Enter Medicine Charge  :"))
                        general = GeneralPatient(patient_id,patient_name,patient_age,no_of_days,med_charge)
                        general.calculate_bill()
                        general.calculate_discount()
                        general.calculate_final_amount()
                        general.generate_bill()

                        hospital.append(general)
                        break
                    case 2:
                        no_of_days = int(input("Enter no of days :"))
                        med_charge = int(input("Enter Medicine Charge  :"))
                        emergency = EmergencyPatient(patient_id,patient_name,patient_age,no_of_days,med_charge)
                        emergency.calculate_bill()
                        emergency.calculate_discount()
                        emergency.calculate_final_amount()
                        emergency.generate_bill()

                        hospital.append(emergency)
                        break
                    case 3:
                        no_of_days = int(input("Enter no of days :"))
                        med_charge = int(input("Enter Medicine Charge  :"))
                        insurance = InsurancePatient(patient_id,patient_name,patient_age,no_of_days,med_charge)
                        insurance.calculate_bill()
                        insurance.calculate_discount()
                        insurance.calculate_final_amount()
                        insurance.generate_bill()

                        hospital.append(insurance)
                        break
                    case 4:
                        no_of_days = int(input("Enter no of days :"))
                        med_charge = int(input("Enter Medicine Charge  :"))
                        corporate = CorporatePatient(patient_id,patient_name,patient_age,no_of_days,med_charge)
                        
                        corporate.calculate_bill()
                        corporate.calculate_discount()
                        corporate.calculate_final_amount()
                        corporate.generate_bill()

                        hospital.append(corporate)
                        break

        
            case 2:
                patient_id = input("Enter Patient ID:")

                for eac_patient in hospital:
                    if eac_patient.patient_id == patient_id:
                        eac_patient.generate_bill()
                else:
                    print("NO record found ")
               

            case 3:
                patient_id = input("Enter Patient ID:")

                for eac_patient in hospital:
                    if eac_patient.patient_id == patient_id:
                        eac_patient.generate_bill()
                else:
                    print("Patient record not found. ")
                
                 
            case 4:
                print("Thank you for using Hospital Management System.\n\n")
                break
            case _:
                print("YOU ENTERED WRONG CHOICE ")