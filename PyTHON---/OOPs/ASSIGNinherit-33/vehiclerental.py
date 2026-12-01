
class Vehicle:
    def __init__(self,vehno,brand,per_rent):
        self.vehicle_number = vehno
        self.brand = brand 
        self.rent_per_day = per_rent
    
    
    @property
    def rent(self):
        return self._rent_per_day

    @rent_per_day.setter
    def rent(self,value):
        if self._rent_per_day>0:
            self._rent_per_day = value 
        else:
            print("Invalid choice ")
 

    @rent_per_day.deleter
    def rent(self):
        del self._rent_per_day
 
    def display_vehicle(self):
        print("Vehicle number :",self.vehicle_number)
        print("Brand          :",self.brand)
        print("Rent per day   :",self.rent_per_day)

    def calculate_rent(self,days):
        return self.rent_per_day * days
        
class Car(Vehicle):
    def __init__(self,vehno,brand,per_rent,seats):
        super().__init__(vehno,brand,per_rent)
        self.number_of_seats = seats 
    
    def display_vehicle(self):
        super().display_vehicle()
        print("Number of seats  :",self.number_of_seats)

     def calculate_rent(self,days):
        super().calculate_rent()
        return self.rent_per_day * days
       
class Bike(Vehicle):
    def __init__(self,vehno,brand,per_ren):
        super().__init__(vehno,brand,per_rent,engine)
        self.engine_cc = engine
    
    def display_vehicle(self):
        super().display_vehicle()
        print("Engine Type      :",self.engine_cc)
  
     def calculate_rent(self,days):
        super().calculate_rent()
            return self.rent_per_day * days
       

vehicle_number = input("Enter Vehicle Number:")
brand = input("Enter Brand:")
rent_per_day = int(input("Enter Rent Per Day:")

print("\n1. Car")
print("2. Bike")

choice = Prompt.ask(
    "Enter vehicle type",
    choices = ["1","2"]
)

if choice=="1":
    number_of_seats = int(input("Enter no of seats "))
    
    car = Car(
        vehicle_number,
        brand,
        rent_per_day,
        number_of_seats
    )
    days =int(input("Enter number of days  :"))

    car.display_vehicle()
    print(f"Total Rent :{car.calculate_rent(days)}")

else:
    engine_cc = int(input("Enter Engine  "))
    
    bike = Bike(
        vehicle_number,
        brand,
        rent_per_day,
        engine_cc
    )
    days =int(input("Enter number of days  :"))

    bike.display_vehicle()
    print(f"Total Rent :{car.calculate_rent(days)}")

