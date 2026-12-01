from abc import ABC,abstractmethod

class Patient(ABC):
    def __init__(self,patient_id,patient_name,patient_age):
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.patient_age = patient_age

    @abstractmethod
    def calculate_bill(self):
        pass
    @abstractmethod
    def calculate_discount(self):
        pass
    @abstractmethod
    def calculate_final_amount(self):
        pass
    @abstractmethod
    def generate_bill(self):
        print("========================================")
        print("            PATIENT BILL")
        print("========================================")
        ids = 1000
        
        print(f"Patient ID       : {self.patient_id}")
        print(f"Patient Name     : {self.patient_name}")
        print(f"Patient Age      : {self.patient_age}")
   
class GeneralPatient(Patient):
    def __init__(self,patient_id,patient_name,patient_age,no_of_days,med_charge):
        super().__init__(patient_id,patient_name,patient_age)
        self.no_of_days = no_of_days
        self.med_charge = med_charge
        self.consul_fee = 500
        self.room_charges = 1000
    
    def calculate_bill(self):
        self.bill = self.no_of_days*(self.room_charges)+self.consul_fee+self.med_charge
        return self.bill 

    
    def calculate_discount(self):
        self.discount = 0
        return self.discount

    
    def calculate_final_amount(self):
        self.final =self.bill - self.discount
        return self.final

    def generate_bill(self):
        super().generate_bill()
        print("Patient Type     : General\n")
        print(f"Consultation Fee : Rs.{self.consul_fee}")
        print(f"Room Charge       : Rs.{self.room_charges } per day")
        print(f"Medicine Charges : Rs.{self.med_charge}")
        print(f"Discount          : No discount")
        print("\n----------------------------------------")
        print(f"Total Hospital Bill : Rs.{self.bill}")
        print(f"Patient Payable     : Rs.{self.final}")
        print("\nBill Status         : GENERATED")
        print("\n========================================")
        
class EmergencyPatient(Patient):
    def __init__(self,patient_id,patient_name,patient_age,no_of_days,med_charge):
        super().__init__(patient_id,patient_name,patient_age)
        self.no_of_days = no_of_days
        self.med_charge = med_charge
        self.consul_fee = 1000
        self.emergency_charge =500
        self.room_charges = 2000

    def calculate_bill(self):
        extra =self.consul_fee+self.emergency_charge 
        self.bill = self.no_of_days*(self.room_charges)+extra+self.med_charge
        return self.bill
    
    def calculate_discount(self):
        self.discount = self.bill * 0.05
        return self.discount

    
    def calculate_final_amount(self):
        self.final =self.bill - self.discount
        return self.final

    def generate_bill(self):
        super().generate_bill()
        print("Patient Type     : Emergency\n")
        print(f"Consultation Fee : Rs.{self.consul_fee}")
        print(f"Emergency Charge : Rs.{self.emergency_charge}")
        print(f"Room Charge       : Rs.{self.room_charges }per day")
        print(f"Medicine Charges : Rs.{self.med_charge}")
        print(f"Discount          : 5 % discount")
        print("\n----------------------------------------")
        print(f"Total Hospital Bill : Rs.{self.bill}")
        print(f"Patient Payable     : Rs.{self.final}")
        print("\nBill Status         : GENERATED")
        print("\n========================================")
        
class InsurancePatient(Patient):
    def __init__(self,patient_id,patient_name,patient_age,no_of_days,med_charge):
        super().__init__(patient_id,patient_name,patient_age)
        self.no_of_days = no_of_days
        self.med_charge = med_charge
        self.consul_fee = 800
       
        self.room_charges = 1500

    def calculate_bill(self):
        extra =self.consul_fee 
        self.bill = self.no_of_days*(self.room_charges)+extra+self.med_charge
        return self.bill
    
    def calculate_discount(self):
        self.insuran = self.bill * 0.7
        return self.insuran

    
    def calculate_final_amount(self):
        self.final =self.bill - self.insuran
        return self.final

    def generate_bill(self):
        super().generate_bill()
        print("Patient Type     : Insurance\n")
        print(f"Consultation Fee : Rs.{self.consul_fee}")
        print(f"Room Charge       : Rs.{self.room_charges }per day")
        print(f"Medicine Charges : Rs.{self.med_charge}")
        print("\n----------------------------------------")
        print(f"Total Hospital Bill : Rs.{self.bill}")
        print(f"Insurance Coverage  : 70%")
        print(f"Insurance Amount    : Rs.{self.insuran}")

        print(f"Patient Payable     : Rs.{self.final}")
        print("\nBill Status         : GENERATED")
        print("\n========================================")
        

class CorporatePatient(Patient):
    def __init__(self,patient_id,patient_name,patient_age,no_of_days,med_charge):
        super().__init__(patient_id,patient_name,patient_age)
        self.no_of_days = no_of_days
        self.med_charge = med_charge
        self.consul_fee = 700
        self.emergency_charge =500
        self.room_charges = 1200

    def calculate_bill(self):
        extra =self.consul_fee 
        self.bill = self.no_of_days*(self.room_charges)+extra+self.med_charge
        return self.bill
    
    def calculate_discount(self):
        self.discount = self.bill * 0.2
        return self.discount
 
    def calculate_final_amount(self):
        self.final =self.bill - self.discount
        return self.final

    def generate_bill(self):
        super().generate_bill()

        print(f"Consultation Fee : Rs.{self.consul_fee}")
        print(f"Room Charge       : Rs.{self.room_charges }per day")
        print(f"Medicine Charges : Rs.{self.med_charge}")
        print("\nCorporate Discount = 20%")
        print("\n----------------------------------------")
        print(f"Total Hospital Bill : Rs.{self.bill}")
        print(f"DISCOUNT of   :{self.discount} rupees")
        print(f"Patient Payable     : Rs.{self.final}")
        print("\nBill Status         : GENERATED")
        print("\n========================================")
        