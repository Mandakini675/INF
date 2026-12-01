
# 3. Appointment Management Package

# Create a package named "appointment".

# Create module:
# appointment_module.py


# Implement:


# a) book_appointment()

# Take appointment details:

# - Appointment ID
# - Patient ID
# - Doctor ID
# - Appointment Date
# - Appointment Time


# Store appointment information.


# b) show_appointments()

# Display all booked appointments.

# ```python
appointments = []


def book_appointment():

    appointment_id = input("Enter appointment ID: ")
    patient_id = input("Enter patient ID: ")
    doctor_id = input("Enter doctor ID: ")
    appointment_date = input("Enter appointment date: ")
    appointment_time = input("Enter appointment time: ")

    appointment = {
        "id": appointment_id,
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "date": appointment_date,
        "time": appointment_time
    }

    appointments.append(appointment)


def show_appointments():

    for each in appointments:
        print("~" * 30)
        print("Appointment ID:", each["id"])
        print("Patient ID:", each["patient_id"])
        print("Doctor ID:", each["doctor_id"])
        print("Appointment Date:", each["date"])
        print("Appointment Time:", each["time"])
        print("~" * 30)


# book_appointment()
# book_appointment()
# show_appointments()

