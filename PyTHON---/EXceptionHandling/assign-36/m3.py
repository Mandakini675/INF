class InvalidAgeForDrivingLicenseException(Exception):
    pass 
class InvalidMarkForDrivingLicenseException(Exception):
    pass 

class Person:
    def __init__(self,name,age,mark):
        self.name = name 
        self.age = age 
        self.mark = mark 
    
    def check_eligibility(self):

        if self.age<1:
            raise InvalidAgeForDrivingLicenseException("Invalid age")
        
        elif self.age<18:
            raise InvalidAgeForDrivingLicenseException("Age should be more than 18 years old")
        
        elif self.mark <1 | self.mark >100:
            raise InvalidMarkForDrivingLicenseException("Invalid mark")
        
        elif self.mark<=80:
            raise InvalidMarkForDrivingLicenseException("Mark should be more than 80")
        else:
            print("Approved")

name = input("Enter your name :")
age = int(input("Enter your age :"))
mark = int(input("Enter your marks :"))
p1 = Person(name,age,mark)
try :
    p1.check_eligibility()
except (InvalidAgeForDrivingLicenseException,InvalidMarkForDrivingLicenseException) as e:
    print(e)