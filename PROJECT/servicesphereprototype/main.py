from model.customer import Customer
from model.provider import Provider
from model.booking import Booking 

from datetime import date,time,datetime

from service.customerservice import CustomerService
from service.providerservice import ProviderService
from service.servicesservice import ServicesService
from service.bookingservice import BookingService
from service.adminservice import AdminService

cust_service = CustomerService()
provider_service = ProviderService()
services_service = ServicesService()
booking_service = BookingService()
def customer_menu():
    while True:
        RESET = "\033[0m"
        PINK = "\033[95m"
        print(f"{PINK}========= CUSTOMER MENU =========")
        print("1. Register")
        print("2. Find Customer")
        print("3. Book a service ")
        print("4. View service")
        print("5. View My Bookings")
        print("6. Back to Main Menu")
        print(f"{RESET}")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            dob = input("Enter DOB (YYYY-MM-DD) or press Enter to skip: ")

            if dob == "":
                dob = None

            customer = Customer(name, phone, dob)

            result = cust_service.register_customer(customer)
            print(result)

        elif choice == "2":
            phone = input("Enter phone number: ")

            result = cust_service.find_customer_by_phone(phone)
            # isinstance() is a built-in Python function that checks whether an object belongs to a particular type.
            # isinstance(object, type)
            if isinstance(result, tuple):
                print("\nCustomer Found!")
                print("ID:", result[0])
                print("Name:", result[1])
                print("Phone:", result[2])
                print("DOB:", result[3])

            else:
                print(result)
        elif choice == "3":
            book_service()

        elif choice =="4":
            view_services()
        
        elif choice == "5":
            cust_id = int(input("Enter your customer ID:"))
            view_customer_bookings(cust_id)
        elif choice == "6":
            break

        else:
            print("Invalid choice. Try again.")

def provider_menu():
    DARK_PINK = "\033[38;5;168m"
    RESET = "\033[0m"
    while True:
        print(f"{DARK_PINK}========= provider MENU =========")
        print("1. Register")
        print("2. Find provider by Phone")
        print("3. View service")
        print("4. Add Offered Service")
        print("5. View My Offered Services")
        print("6. View My Bookings")
        print("7. View Pending Requests")
        print("8. Respond to Booking")
        print("9. Back to Main Menu")
        print(f"{RESET}")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            
            provider = Provider(name, phone)

            result = provider_service.register_provider(provider)
            print(result)
    
    # ------------------>>>2

        elif choice == "2":
            phone = input("Enter phone number: ")

            result = provider_service.find_provider_by_phone(phone)
            # isinstance() is a built-in Python function that checks whether an object belongs to a particular type.
            # isinstance(object, type)
            if isinstance(result, tuple):
                print("\nprovider Found!")
                print("ID:", result[0])
                print("Name:", result[1])
                print("Phone:", result[2])
                print("Active:", result[3])

            else:
                print(result)

        elif choice =="3":
            view_services()
    # ------------------>>>
        elif choice == "4":
            # verifying provider
            phone = input("Enter phone number: ")
            result = provider_service.find_provider_by_phone(phone)
            if isinstance(result, tuple):
                provider_id = result[0]
                view_services()
                service_id = int(input("Enter the service ID of service:"))
                res = provider_service.add_provider_service(provider_id,service_id)
                print(res)
            else:
                print(result)
    # --------------------->>>
        elif choice == "5":
            phone = input("Enter phone number: ")
            result = provider_service.find_provider_by_phone(phone)
            if isinstance(result, tuple):
                provider_id = result[0]
                print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                print(f"|Provider ID: {result[0]} | Name: {result[1]}|")
                print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
                offered = provider_service.get_services_by_provider(provider_id)

                if isinstance(offered,list):
                    for ser in offered:
                        print(f"Service ID: {ser[0]} | Service: {ser[1]}")
                else:
                    print(offered)
            else:
                print(result)      
    
    # ------------------>>>r
        elif choice == "6":
            provider_id = int(input("Enter the provider ID :"))

            view_provider_bookings(provider_id)
    # ------------------->>>
        elif choice == "7":
            provider_id = int(input("Enter the provider ID: "))
            view_pending_provider_bookings(provider_id)
    #------------------>>>
        elif choice == "8":
            provider_id = int(input("Enter the provider ID: "))
            respond_to_booking(provider_id)
    # ------------------>>>r
        elif choice == "9":
            break
    # ------------------>>>
        else:
            print("Invalid choice. Try again.")
            
# -------------------->>>>
def admin_menu():
    while True:
        RESET = "\033[0m"
        GOLD = "\033[38;2;255;215;0m"

        print(f"{GOLD}========= ADMIN MENU =========")
        print("1. Platform overview")
        print("2. View All Bookings")
        print("3. Back to Main Menu")
        print(f"{RESET}")

        choice = input("Enter your choice: ")
        if choice == "1":
            platform_overview()
        elif choice == "2":
            view_all_bookings()
        elif choice == "3":
            break
        else:
            print("Invalid choice. Try again.")

# ---------------------showing services-->>>>>..
def view_services():
    data = services_service.get_all_services()
    print(f"{'ID':<12}{'SERVICE NAME':<27}{'PRICE':<16}{'DURATION':<12}{'ACTIVE'}")
    print("-" * 65)
    for eachdt in data:
        print(f"{eachdt.id:<12}{eachdt.name:<27}{eachdt.price:<16}{eachdt.duration:<12}{eachdt.active}")
        print()
    print("---------------```---------------")
# --------------------->>>>>>>>>bookingservice
def book_service():

    # 1: Get customer ID and selected service ID
    try:
        cust_id = int(input("Enter customer ID: "))
        service_id = int(input("Enter service ID: "))
    except ValueError:
        print("IDs must be numeric")
        return

    # 2: Fetch providers who offer the selected service
    provider_service = ProviderService()

    providers = provider_service.get_providers_by_service(service_id)
    
    # 3: Check whether any providers are available for this service
    if not providers:
        print("No providers available for this service.")
        return

    #4: Display the providers returned by the DAO/Service layer
    print("\nAvailable Providers:\n")
    for provider in providers:
        print(f"Provider ID: {provider[0]} | Name: {provider[1]}")
    print("\n")
    #5: Let the customer select a provider from the displayed list
    try:
        provider_id = int(input("Enter provider ID from the above list: "))
    except ValueError:
        print("Provider ID must be numeric.")
        return

    #6: Validate that the selected provider actually belongs to the list
    available_provider_ids = [provider[0] for provider in providers]

    if provider_id not in available_provider_ids:
        print("Invalid provider selection.")
        return

    #7: Collect booking date and time
    booking_date = input("Enter booking date (YYYY-MM-DD): ")
    start_time = input("Enter start time (HH:MM): ")
    end_time = input("Enter end time (HH:MM): ")

    #8: Convert the entered strings into Python date and time objects
    try:
        booking_date = datetime.strptime(booking_date, "%Y-%m-%d").date()
        start_time = datetime.strptime(start_time, "%H:%M").time()
        end_time = datetime.strptime(end_time, "%H:%M").time()
    except ValueError:
        print("Invalid date or time format.")
        return

    #9: Get the booking amount
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Amount must be numeric.")
        return

    # 10: Create a Booking object with all collected data
    booking = Booking(
        cust_id,
        provider_id,
        service_id,
        booking_date,
        start_time,
        end_time,
        amount
    )

    service = BookingService()
    result = service.add_booking(booking)

    # 11: Display the result of the booking operation
    print("\n")
    print(result)
# ------------------------------->>>>>>>>>>>1

def view_all_bookings():
    bs = BookingService()    
    ans = bs.get_all_bookings()
    if not ans:
        print("NO BOOKINGS Available..")
    
    else:
        for b in ans:
            print("=" * 40)
            print(f"Booking ID   : {b[0]}")
            print(f"Customer     : {b[1]}")
            print(f"Provider     : {b[2]}")
            print(f"Service      : {b[3]}")
            print(f"Date         : {b[4]}")
            print(f"Time         : {b[5]} - {b[6]}")
            print(f"Amount       : ₹{b[7]}")
            print(f"Status       : {b[8]}")
            print("=" * 40)
# --------------------->>>>>>>>>>>>>>>>>>>>>..
def view_customer_bookings(cust_id):
    bs = BookingService()    
    records = bs.get_customer_bookings(cust_id)

    if not records:
        print("NO booking Found..")
        return 
     
    print("\n" + "=" * 65)
    print("                  MY BOOKING HISTORY")
    print("=" * 65)

    for booking in records:
        booking_id, service_name, provider_name, booking_date, start_time, end_time, status = booking

        print(f"\nBooking ID   : {booking_id}")
        print(f"Service      : {service_name}")
        print(f"Provider     : {provider_name}")
        print(f"Date         : {booking_date}")
        print(f"Time         : {start_time} - {end_time}")
        print(f"Status       : {status}")
        print("-" * 65)

    
# --------------------->>>>>>>>>>>>>>>>>>>>>..
def view_provider_bookings(provider_id):
    bs = BookingService()    
    records = bs.get_provider_bookings(provider_id)

    if not records:
        print("NO booking Found..")
        return 
    
    print("\n" + "=" * 65)
    print("                  MY BOOKING HISTORY")
    print("=" * 65)

    for booking in records:
        booking_id, service_name, customer_name, booking_date, start_time, end_time, status = booking

        print(f"\nBooking ID   : {booking_id}")
        print(f"Service      : {service_name}")
        print(f"Customer     : {customer_name}")
        print(f"Date         : {booking_date}")
        print(f"Time         : {start_time} - {end_time}")
        print(f"Status       : {status}")
        print("-" * 65)
   
# --------------------->>>>>>>>>>>>>>>>>>>>>..
def view_pending_provider_bookings(provider_id):
    bs = BookingService()
    records = bs.get_pending_provider_bookings(provider_id)

    if not records:
        print("\nNo pending booking requests.")
        return

    print("\n" + "=" * 65)
    print("              PENDING BOOKING REQUESTS")
    print("=" * 65)

    for booking in records:
        booking_id, service_name, customer_name, booking_date, start_time, end_time, status = booking

        print(f"\nBooking ID   : {booking_id}")
        print(f"Service      : {service_name}")
        print(f"Customer     : {customer_name}")
        print(f"Date         : {booking_date}")
        print(f"Time         : {start_time} - {end_time}")
        print(f"Status       : {status}")
        print("-" * 65)

# -------------------->>>>
def respond_to_booking(provider_id):
    bs = BookingService()
    records = bs.get_pending_provider_bookings(provider_id)

    if not records:
        print("\nNo pending booking requests.")
        return

    print("\n" + "=" * 65)
    print("              PENDING BOOKING REQUESTS")
    print("=" * 65)

    for booking in records:
        booking_id, service_name, customer_name, booking_date, start_time, end_time, status = booking

        print(f"\nBooking ID   : {booking_id}")
        print(f"Service      : {service_name}")
        print(f"Customer     : {customer_name}")
        print(f"Date         : {booking_date}")
        print(f"Time         : {start_time} - {end_time}")
        print(f"Status       : {status}")
        print("-" * 65)

    booking_id = int(input("\nEnter booking ID to respond to: "))

    available_booking_ids = [booking[0] for booking in records]

    if booking_id not in available_booking_ids:
        print("Invalid booking ID.")
        return

    print("\n1. Confirm booking")
    print("2. Reject booking")

    choice = input("Enter your choice: ")

    if choice == "1":
        status = "Confirmed"
    elif choice == "2":
        status = "Rejected"
    else:
        print("Invalid choice.")
        return

    message = bs.update_booking_status(booking_id, status)
    print(message)
# ----------------------->>>>>>>>>>>>..
def platform_overview():
    admin_service = AdminService()

    stats = admin_service.get_platform_counts()
    status_counts = admin_service.get_booking_status_counts()

    if stats is None or status_counts is None:
        print("Unable to retrieve platform statistics.")
        return

    print("\n========= PLATFORM OVERVIEW =========")
    print(f"Total Customers       : {stats['total_customers']}")
    print(f"Total Providers       : {stats['total_providers']}")
    print(f"Total Services        : {stats['total_services']}")
    print(f"Total Bookings        : {stats['total_bookings']}")

    print("\n------ Booking Status ------")
    print(f"Pending Bookings      : {status_counts['Pending']}")
    print(f"Confirmed Bookings    : {status_counts['Confirmed']}")
    print(f"Rejected Bookings     : {status_counts['Rejected']}")

    print("====================================")
# ---------------**************MAIN MENU**************------>>>>>>>>>>>>>>>>>>>>>..

def main_menu():
        
    while True:
        BLUE = "\033[94m"
        RESET = "\033[0m"
        PINK = "\033[95m"
        # print(f"{BLUE}Some blue text")
        print(f"{BLUE}==================================")
        print("|    Mini ServiceSphere            |")
        print("|      1. Customer                 |")
        print("|      2. Provider                 |")
        
        print("|      3. Admin                    |")
        print("|      4. Exit                     |")
        print("|                                  |")
        print(f"===================================={RESET}")
        try:
            choice = int(input("Enter your choice:"))
            if choice == 1:
                customer_menu()
            elif choice == 2:
                provider_menu()

            # elif choice == 3:
            #     book_service()

            elif choice == 3:
                admin_menu()
                print("Admin section selected.")

            elif choice == 4:
                SKY_BLUE = "\033[38;5;117m"
                
                print(f"{SKY_BLUE}Exiting Mini ServiceSphere...{RESET}")
                print()
                break

            else:
                print("Invalid choice. Please select 1-4.")

        except ValueError:
            print("Invalid input. Please enter a number.")

# starting from here

main_menu()