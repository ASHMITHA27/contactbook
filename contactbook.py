contacts = {}

while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")

        # Check phone number length
        if len(phone) != 10 or not phone.isdigit():
            print("Error: Phone number must be exactly 10 digits!")
            continue

        address = input("Enter address: ")

        contacts[name] = {
            "phone": phone,
            "address": address
        }

        print("Contact added!")

    elif choice == "2":
        print("\n--- Contact List ---")
        if not contacts:
            print("No contacts available.")
        else:
            for name, info in contacts.items():
                print(f"{name} : {info['phone']} , {info['address']}")

    elif choice == "3":
        name = input("Enter name to search: ")
        if name in contacts:
            print("Phone:", contacts[name]["phone"])
            print("Address:", contacts[name]["address"])
        else:
            print("Contact not found.")

    elif choice == "4":
        name = input("Enter name to delete: ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted!")
        else:
            print("Contact not found.")

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice.")
