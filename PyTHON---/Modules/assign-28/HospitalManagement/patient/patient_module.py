
# Requirements:

# 1. Patient Management Package

# Create a package named "patient".

# Create module:
# patient_module.py


# Implement the following functions:

patients = []
def add_patient():
    
    pat_id = input("Enter your patient id: ")
    pat_name = input("Enter your name : ")
    pat_age = int(input("Enter your age :"))
    pat_gender = input("Enter patient gender (M/F) :")
    pat_disease = input("Enter your disease name: ")
        
    patient = {
        "id": pat_id,
        "name": pat_name,
        "age": pat_age,
        "gender": pat_gender,
        "disease": pat_disease       
    }
    patients.append(patient)

def display_patients():
    for each in patients:
          print("Patient ID    :",each["id"])
          print("Patient Name  : ",each["name"])
          print("Patient age   : ",each["age"])
          print("Patient gender: ",each["gender"])
          print("Patient disease: ",each["disease"])
        
   

def search_patient():
    idie = input("ENTER id to seach by id")
    for each in patients:
       if idie in each["id"]:
           return each
# if "__name__" == "__main__":
#   add_patient()
#   add_patient()
#   display()