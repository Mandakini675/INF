

# Assignment 6: Electricity Bill Calculator

# An electricity board wants to calculate a customer's electricity bill based on units consumed.

# Create a class ElectricityBill with the following attributes:

# Consumer number

# Consumer name

# Units consumed

# Rate per unit

# Fixed charge

# Create the following methods:

# calculate_energy_charge() – Calculate units × rate per unit.

# calculate_total_bill() – Add energy charge and fixed charge.

# display_bill() – Display consumer details and bill amount.

# Sample data:

# Consumer Number: 501
# Consumer Name: Amit
# Units Consumed: 250
# Rate Per Unit: 6
# Fixed Charge: 100

# Expected result:

# Energy Charge: 1500
# Total Bill: 1600

class ElectricityBill:
    def __init__(self, consumer_no, name, units, rate, fixed_charge):
        self.consumer_no = consumer_no
        self.name = name
        self.units = units
        self.rate = rate
        self.fixed_charge = fixed_charge

    def calculate_energy_charge(self):
        return self.units * self.rate

    def calculate_total_bill(self):
        return self.calculate_energy_charge() + self.fixed_charge

    def display_bill(self):
        print("Consumer Number :", self.consumer_no)
        print("Consumer Name   :", self.name)
        print("Units Consumed  :", self.units)
        print("Rate Per Unit   :", self.rate)
        print("Fixed Charge    :", self.fixed_charge)
        print("Energy Charge   :", self.calculate_energy_charge())
        print("Total Bill      :", self.calculate_total_bill())


e1 = ElectricityBill(501, "Amit", 250, 6, 100)

e1.display_bill()