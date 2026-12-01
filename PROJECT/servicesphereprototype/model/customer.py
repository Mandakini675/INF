class Customer:
    def __init__(self, name, phone, dob=None, cust_id=None):
        self.cust_id = cust_id
        self.name = name
        self.phone = phone
        self.dob = dob