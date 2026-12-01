def provider_menu():
    while True:
        print("\n========= provider MENU =========")
        print("1. Register")
        print("2. Find provider by Phone")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            dob = input("Enter DOB (YYYY-MM-DD) or press Enter to skip: ")

            if dob == "":
                dob = None

            provider = provider(name, phone, dob)

            result = cust_service.register_provider(provider)
            print(result)

        elif choice == "2":
            phone = input("Enter phone number: ")

            result = cust_service.find_provider_by_phone(phone)
            # isinstance() is a built-in Python function that checks whether an object belongs to a particular type.
            # isinstance(object, type)
            if isinstance(result, tuple):
                print("\nprovider Found!")
                print("ID:", result[0])
                print("Name:", result[1])
                print("Phone:", result[2])
                print("DOB:", result[3])

            else:
                print(result)

        elif choice == "3":
            break

        else:
            print("Invalid choice. Try again.")
