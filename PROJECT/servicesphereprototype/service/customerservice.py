from dao.customerdao import CustomerDao

class CustomerService:
    def __init__(self):
        # we have made a cunstructor for calling dao 
        self.dao = CustomerDao()
    
    def register_customer(self,customer):
        phone = "".join(customer.phone.split())
        customer.phone = phone
        
        if not customer.name.strip():
            return "Name cannot be empty."

        if not customer.phone.strip():
            return "Phone cannot be empty."
        
        existing_customer = self.dao.get_customer_by_phone(customer.phone)

        if existing_customer:
            return "Customer Already Exists."

        result = self.dao.add_customer(customer)

        if result:
            return "Customer Registered successfully"

        return "Registration Failed"
    # ----------------------------------
    def find_customer_by_phone(self, phone):

        if not phone.strip():
            return "Phone cannot be empty."

        customer = self.dao.get_customer_by_phone(phone)

        if customer is None:
            return "Customer not found."

        return customer