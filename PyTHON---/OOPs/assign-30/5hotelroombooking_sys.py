
# Question 5: Hotel Room Booking System
# Scenario

# A hotel wants to generate the final bill of guests based on the duration of their stay.

# Requirements

# Create a class named Guest with:

# guest_id
# guest_name
# number_of_days
# room_charge_per_day

# Initialize the values using a constructor.

# Calculations
# Room Bill = Number of Days × Room Charge Per Day
# GST = 12% of Room Bill
# Final Bill = Room Bill + GST
# Sample Input
# Enter Guest ID : G101
# Enter Guest Name : Rohan Mehta
# Enter Number of Days : 4
# Enter Room Charge Per Day : 2500
# Sample Output
# ------ Hotel Bill ------
# Guest ID              : G101
# Guest Name            : Rohan Mehta
# Number of Days        : 4
# Room Charge Per Day   : ₹2500.0
# Room Bill             : ₹10000.0
# GST (12%)             : ₹1200.0
# Final Bill            : ₹11200.0


class guest:
    def __init__(self,idie,name,days,charge):
        self.guest_id = idie
        self.guest_name = name 
        self.number_of_days = days
        self.room_charge_per_day = charge
    
    def room_bill(self):
        return self.number_of_days*self.room_charge_per_day

    def bill_gst(self):
        return 12*self.room_bill()/100

    def display_finalbill(self):
        print("------ Hotel Bill ------")
        print("Guest ID              : ",self.guest_id)
        print("Guest Name            : ",self.guest_name)
        print("Number of Days        : ",self.number_of_days)
        print("Room Charge Per Day   : ₹",self.room_charge_per_day)
        print("Room Bill             : ₹",self.room_bill())
        print("GST (12%)             : ₹",self.bill_gst())
        print("Final Bill            : ₹",self.room_bill()+self.bill_gst())

idie = input("enter id")
name = input("enter your name ")
days = int(input("Enter the no of days wanna stay "))
charge = int(input("Enter the per day charges"))
g1 = guest(idie,name,days,charge)
g1.display_finalbill()