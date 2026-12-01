
# Question 2: Electricity Bill Calculator
# Scenario
# An electricity company wants to generate monthly bills for its customers.
# Requirements
# Create a class named Customer with:

# customer_id
# customer_name
# units_consumed

# Initialize the values using a constructor.

# Calculations
# Cost per Unit = ₹8
# Fixed Charge = ₹150
# Total Bill = (Units × 8) + 150
# Sample Input
# Enter Customer ID : C101
# Enter Customer Name : Amit Verma
# Enter Units Consumed : 350
# Sample Output
# ------ Electricity Bill ------
# Customer ID       : C101
# Customer Name     : Amit Verma
# Units Consumed    : 350
# Total Bill Amount : ₹2950.0


class ElectricityBill:
    rate = 8
    fixed_charge =150
    def __init__(self, consumer_id, name, units):
        self.consumer_id = consumer_id
        self.name = name
        self.units = units
       
    def calculate_energy_charge(self):
        return self.units * self.rate

    def calculate_total_bill(self):
        return self.calculate_energy_charge() + self.fixed_charge

    def display_bill(self):
        print("------ Electricity Bill ------")
        print("Consumer ID :", self.consumer_id)
        print("Consumer Name   :", self.name)
        print("Units Consumed  :", self.units)
        print("Total Bill      :", self.calculate_total_bill())


e1 = ElectricityBill(501, "Amit", 350, )

e1.display_bill()