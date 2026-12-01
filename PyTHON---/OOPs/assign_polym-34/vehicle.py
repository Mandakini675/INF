
class Vehicle:
    def __init__(self,no,brand,rent):

        self.vehicle_no = no 
        self.brand = brand 
        self.rent_per_day = rent 
    
    def calculate_rent(self,days):
        self.days = days 
        self.rent = self.days *self.rent_per_day  
        return  self.rent 

    def display_vehicle(self):
        print("----- Rental Details -----")
        print("Vehicle number :",self.vehicle_number)
        print("Brand          :",self.brand)
        print("Rent per day   :",self.rent_per_day)
   

class Car(Vehicle):
    def __init__(self,no,brand,rent):
        super().__init__(no,brand,rent)
    
    def calculate_rent(self,days):
        base = super().calculate_rent(days)
        self.final = base+500
        return  self.final

    def display_vehicle(self):
        print("Number of Days : ",self.days)
        print("Vehicle Type   : Car")
        print("Rental Amount  : ",self.rent)
        print("Service Charge :  500")
        print("Final Amount   : ",self.final)

class Bike(Vehicle):
    def __init__(self,no,brand,rent):
        super().__init__(no,brand,rent)

    def calculate_rent(self,days):
        base = super().calculate_rent(days)
        self.final = base+200
        return  self.final

    def display_vehicle(self):
        print("Number of Days : ",self.days)
        print("Vehicle Type   : Bike")
        print("Rental Amount  : ",self.rent)
        print("Service Charge :  500")
        print("Final Amount   : ",self.final)

no = input("Enter Vehicle Number:")
brand = input("Enter Brand   :")
rent = int(input("Enter rent per day"))
day = int(input("Enter Number of Days: "))
typ = input("Enter Vehicle Type: car/bike").lower()

if typ == "car":
    car = Car(no,brand,rent)
    car.calculate_rent(day)
    car.display_vehicle()
else:
    bike = Bike(no,brand,rent)
    bike.calculate_rent(day)
    bike.display_vehicle()
