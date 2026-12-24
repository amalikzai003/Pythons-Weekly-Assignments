
suppliers = []

while True:
    print("\n===== SUPPLIER MANAGEMENT SYSTEM =====")
    print("1. Add Supplier")
    print("2. View Suppliers")
    print("3. Search Supplier")
    print("4. Update Supplier")
    print("5. Delete Supplier")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Supplier Name: ")
        phone = input("Phone Number: ")
        address = input("Address: ")

        supplier = {
            "name": name,
            "phone": phone,
            "address": address
        }

        suppliers.append(supplier)
        print("Supplier added successfully!")

    elif choice == "2":
        if not suppliers:
            print("No suppliers found.")
        else:
            for i, supplier in enumerate(suppliers, start=1):
                print(f"\nSupplier {i}")
                print("Name:", supplier["name"])
                print("Phone:", supplier["phone"])
                print("Address:", supplier["address"])

    elif choice == "3":
        search_name = input("Enter supplier name: ")

        found = False

        for supplier in suppliers:
            if supplier["name"].lower() == search_name.lower():
                print("Supplier Found!")
                print(supplier)
                found = True

        if not found:
            print("Supplier not found.")

    elif choice == "4":
        name = input("Enter supplier name to update: ")

        for supplier in suppliers:
            if supplier["name"].lower() == name.lower():
                supplier["phone"] = input("New phone: ")
                supplier["address"] = input("New address: ")
                print("Supplier updated!")
                break
        else:
            print("Supplier not found.")

    elif choice == "5":
        name = input("Enter supplier name to delete: ")

        for supplier in suppliers:
            if supplier["name"].lower() == name.lower():
                suppliers.remove(supplier)
                print("Supplier deleted!")
                break
        else:
            print("Supplier not found.")

    elif choice == "6":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Try again.")
