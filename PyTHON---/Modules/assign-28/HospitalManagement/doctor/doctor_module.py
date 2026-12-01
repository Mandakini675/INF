
# 2. Doctor Management Package

# Create a package named "doctor".

# Create module:
# doctor_module.py


# Implement the following functions:

doctors = []

def add_doctor():

   doctor_id = input("Enter doctors id ")
   name = input("Enter doctors name :")
   specialization = input("Enter the specialization :")
   experience = input("Enter your experience in years and months")
   fees = input("Enter the consulation Fees:")
   
   doctor = { "id": doctor_id, "name": name, "specialization": specialization, "experience": experience, "fees": fees }
  
   doctors.append(doctor)


def display_doctors():
     print("Details are here ---->")
     for each in doctors:
        print("~"*30)
        print(" Doctor ID ", each["id"])
        print("Doctor Name ",each["name"])
        print("Specialization",each["specialization"])
        print("Experience ",each["experience"])
        print("Consultation Fees",each["fees"])
        print("~"*30)
