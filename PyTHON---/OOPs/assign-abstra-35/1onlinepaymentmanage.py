from abc import ABC,abstractmethod

class Payment(ABC):

    def __init__(self, customer_name, order_id, order_amount):
        self.customer_name = customer_name
        self.order_id = order_id
        self.order_amount = order_amount
    
    @abstractmethod
    def validate_payment(self):
        pass

    @abstractmethod
    def calculate_processing_fee(self):
        pass 

    @abstractmethod
    def  authenticate_payment(self):
        pass

    @abstractmethod 
    def process_payment(self):
        pass
    
    @abstractmethod
    def generate_receipt(self):
        pass 

    def display_reciept(self):
       
        print("========================================")
        print("          PAYMENT PROCESSING")
        print("========================================")

        print("Customer Name       : ",self.customer_name)
        print("Order ID            : ",self.order_id)
        

# ~~~~~~~~~~~~~~~~~~-========================
class UPIPayment(Payment):
    def __init__(self,customer_name, order_id, order_amount,idy,pin):
        super().__init__(customer_name, order_id, order_amount)
        self.upi_id = idy 
        self.pin = pin

    def calculate_processing_fee(self):
        print("processing fee : ")
        self.final = self.order_amount*0
        return self.final 
    
    def validate_payment(self):
        print("Validating payment details...")
        print("Payment details validated successfully.")

    def  authenticate_payment(self):
        print("Authenticating payment...")
        print("Authentication successful.")

    def process_payment(self):
        print("Processing payment...")
        print("Payment processed successfully.")
    
    def generate_receipt(self):
        print("Transaction ID      : TXN785421")
        print("Payment Status      : SUCCESS")
    
    def display_reciept(self):
        super().display_reciept()
        print("Payment Method      : UPI")
        print(f"Order Amount        : Rs.{self.order_amount}")
        print(f"Processing Fee      : Rs.{self.final}")
        print(f"Final Amount        : Rs.{self.order_amount+self.final}")

# ~~~~~~~~~~~~~~~~~~------------------------
class CreditCardPayment(Payment):

    def __init__(self,customer_name, order_id, order_amount,numb,name,cvv,date):
        super().__init__(customer_name, order_id, order_amount)
        self.card_numb = numb
        self.name = name
        self.cvv = cvv
        self.date = date

    def calculate_processing_fee(self):
        print("processing fee :")
        self.final = self.order_amount * 0.02

    def validate_payment(self):
        print("Validating payment details...")
        print("Payment details validated successfully.")

    def  authenticate_payment(self):
        print("Authenticating payment...")
        print("Authentication successful.")

    def process_payment(self):
        print("Processing payment...")
        print("Payment processed successfully.")
    
    def generate_receipt(self):
        print("Transaction ID      : TXN785421")
        print("Payment Status      : SUCCESS") 

    def display_reciept(self):
        super().display_reciept()
        print("Payment Method      : credit card")
        print(f"Order Amount        : Rs.{self.order_amount}")
        print(f"Processing Fee      : Rs.{self.final}")
        print(f"Final Amount        : Rs.{self.order_amount+self.final}")

# ~~~~~~~~~~~~~~~~~~-------------------
class DebitCardPayment(Payment):
    def __init__(self,customer_name, order_id, order_amount,numb,name,cvv,date):
        super().__init__(customer_name, order_id, order_amount)
        self.debit_numb = numb
        self.name = name
        self.cvv = cvv
        self.date = date

    def calculate_processing_fee(self):
        print("processing fee :")
        self.final = self.order_amount *0.01
        return self.final
    
    def validate_payment(self):
        print("Validating payment details...")
        print("Payment details validated successfully.")

    def  authenticate_payment(self):
        print("Authenticating payment...")
        print("Authentication successful.")

    def process_payment(self):
        print("Processing payment...")
        print("Payment processed successfully.")
    
    def generate_receipt(self):
        print("Transaction ID      : TXN785421")
        print("Payment Status      : SUCCESS") 

    def display_reciept(self):
        super().display_reciept()
        print("Payment Method      : DEBIT CARD ")
        print(f"Order Amount        : Rs.{self.order_amount}")
        print(f"Processing Fee      : Rs.{self.final}")
        print(f"Final Amount        : Rs.{self.order_amount+self.final}")

# ~~~~~~~~~~~~~~~~~~----------------
class NetBankingPayment(Payment):
    def __init__(self,customer_name, order_id, order_amount,acc,name,idyy):
        super().__init__(customer_name, order_id, order_amount)
        self.acc_no = acc
        self.name = name
        self.idy = idyy
        
    def calculate_processing_fee(self):
        print("processing fee :")
        self.final = self.order_amount *0.05
        return self.final
    
    def validate_payment(self):
        print("Validating payment details...")
        print("Payment details validated successfully.")

    def  authenticate_payment(self):
        print("Authenticating payment...")
        print("Authentication successful.")

    def process_payment(self):
        print("Processing payment...")
        print("Payment processed successfully.")
    
    def generate_receipt(self):
        print("Transaction ID      : TXN785421")
        print("Payment Status      : SUCCESS") 
    
    def display_reciept(self):
        super().display_reciept()
        print("Payment Method      : BANKING method")
        print(f"Order Amount        : Rs.{self.order_amount}")
        print(f"Processing Fee      : Rs.{self.final}")
        print(f"Final Amount        : Rs.{self.order_amount+self.final}")

# ~~~~~~~~~~~~~~~~~~--------------------
class WalletPayment(Payment):
    def __init__(self,customer_name, order_id, order_amount,no,mob,pin):
        super().__init__(customer_name, order_id, order_amount)

        self.wallet_no = no
        self.mob_no = mob
        self.w_pin = pin

    def calculate_processing_fee(self):
        print("processing fee :")
        self.final = self.order_amount *0.015
        return self.final
    
    def validate_payment(self):
        print("Validating payment details...")
        print("Payment details validated successfully.")

    def  authenticate_payment(self):
        print("Authenticating payment...")
        print("Authentication successful.")

    def process_payment(self):
        print("Processing payment...")
        print("Payment processed successfully.")
    
    def generate_receipt(self):
        print("Transaction ID      : TXN785421")
        print("Payment Status      : SUCCESS")

   
        
    def display_reciept(self):
        super().display_reciept()
        print("Payment Method      : WALLET ")
        print(f"Order Amount        : Rs.{self.order_amount}")
        print(f"Processing Fee      : Rs.{self.final}")
        print(f"Final Amount        : Rs.{self.order_amount+self.final}")

# global list of 
paymentdb = []
while True:
        
    print("=============================================")
    print("         ONLINE PAYMENT SYSTEM")
    print("=============================================")

    print("\n1. Make Payment")
    print("2. View Payment Details")
    print("3. Exit")

    choice = int(input("Enter your choice :")) 

    match choice:
       
        case 1:
            print("\nThe company supports different payment methods:\n")

            customer_name = input("Enter costomer name :")
            order_id = input("Enter your id :")
            order_amount = int(input("Enter the amount :"))

            print("\n1. UPI")
            print("2. Credit Card")
            print("3. Debit Card")
            print("4. Net Banking")
            print("5. Wallet")
            while True:

                ch = int(input("Enter your choice :"))

                if ch == 1:
                    print("------------------------------------------------------------")
                    print("UPI:")
                    print("------------------------------------------------------------")
                    idy = input("Enter your UPI ID:")
                    pin = input("Enter your UPI PIN:")
                    # obj 
                    upi = UPIPayment(customer_name,order_id,order_amount,idy,pin)
                    upi.calculate_processing_fee()
                    upi.display_reciept()
                    upi.validate_payment()
                    upi.authenticate_payment()
                    upi.process_payment()
                    upi.generate_receipt()
                    paymentdb.append(upi)
                    break 

                elif ch == 2:
                    print("------------------------------------------------------------")
                    print("CREDIT CARD:")
                    print("------------------------------------------------------------")
                    
                    numb = input("Enter your card number :")
                    name = input("Enter yout Card Holder Name :")
                    cvv = input("Enter your CVV :")
                    date = input("Enter your Expiry date :")

                    # obj
                    creditcard = CreditCardPayment(customer_name,order_id,order_amount,numb,name,cvv,date)
                    creditcard.calculate_processing_fee()   

                    creditcard.display_reciept()
                    creditcard.validate_payment()
                    creditcard.authenticate_payment()
                    creditcard.process_payment()
                    creditcard.generate_receipt()
                    paymentdb.append(creditcard)
                    break 

                elif ch ==3:
                    print("------------------------------------------------------------")
                    print("DEBIT CARD:")
                    print("------------------------------------------------------------")
                    numb = input("Enter your card number :")
                    name = input("Enter yout Card Holder Name :")
                    cvv = input("Enter your CVV :")
                    date = input("Enter your Expiry date :")
                    # obj
                    debitcard = DebitCardPayment(customer_name,order_id,order_amount,numb,name,cvv,date)
                    debitcard.calculate_processing_fee()
                   
                    debitcard.display_reciept()
                    debitcard.validate_payment()
                    debitcard.authenticate_payment()
                    debitcard.process_payment()
                    debitcard.generate_receipt()
                    paymentdb.append(debitcard)
                    break 

                    
                elif ch ==4:
                    print("------------------------------------------------------------")
                    print("NET BANKING:")
                    print("------------------------------------------------------------")
                    acc_no = input("Enter your Account Number :")
                    name = input("Enter yout Bank Name :")
                    idy = input("Enter your Customer ID:")
                    
                    netbanking = NetBankingPayment(customer_name,order_id,order_amount,acc_no,name,idy)
                    netbanking.display_reciept()
                    netbanking.calculate_processing_fee
                    netbanking.validate_payment()
                    netbanking.authenticate_payment()
                    netbanking.process_payment()
                    netbanking.generate_receipt().validate_payment()
                    paymentdb.append(netbanking)
                    break

                elif ch ==5:
                    print("------------------------------------------------------------")
                    print("WALLET:")
                    print("------------------------------------------------------------")
                    wallet_no = input("Enter your Wallet number:")
                    mob_no = input("Enter your Mobile Number:")
                    w_pin = input("Enter your wallet pin :")
                    # obj 
                    wallet = WalletPayment(customer_name,order_id,order_amount,wallet_no,mob_no,w_pin)
                    wallet.display_reciept()
                    wallet.calculate_processing_fee()
                    wallet.validate_payment()
                    wallet.authenticate_payment()
                    wallet.process_payment()
                    wallet.generate_receipt().validate_payment()
                    paymentdb.append(wallet)
                
                    # wallet.calculate_processing_fee()
                    break
                else:
                    print("Etered wrong choice:")

        case 2:
            print("----------------------------")
            print(" VIEW PAYMENT DETAILS")
            print("------------------------------")
            order_id = input("Enter your order id :")
            for i in paymentdb:
                if i.order_id ==order_id:
                    i.display_reciept()
                    break
            else:
                print("Payment record not found.")
        case 3:
            print("-----------exited!!!!!!!!!!!")
            break



# ========================================
#           PAYMENT PROCESSING
# ========================================

# Customer Name       : Rahul
# Order ID            : ORD1052
# Payment Method      : Credit Card

# Order Amount        : Rs.5000.00
# Processing Fee      : Rs.100.00
# Final Amount        : Rs.5100.00

# Validating payment details...
# Payment details validated successfully.

# Authenticating payment...
# Authentication successful.

# Processing payment...
# Payment processed successfully.

# Transaction ID      : TXN785421
# Payment Status      : SUCCESS

# ========================================
