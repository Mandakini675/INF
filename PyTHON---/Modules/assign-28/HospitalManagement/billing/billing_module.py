
def generate_bill():

    patient_id = input("Enter patient ID: ")
    consultation_charges = float(input("Enter consultation charges: "))
    medicine_cost = float(input("Enter medicine cost: "))
    test_charges = float(input("Enter test charges: "))

    total_bill = consultation_charges + medicine_cost + test_charges

    print("~" * 30)
    print("        HOSPITAL BILL")
    print("~" * 30)
    print("Patient ID:", patient_id)
    print("Consultation Charges:", consultation_charges)
    print("Medicine Cost:", medicine_cost)
    print("Test Charges:", test_charges)
    print("Total Bill:", total_bill)
    print("~" * 30)

