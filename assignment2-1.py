
contacts = {}

while True:
    print("==== CONTACT BOOK ====")
    print("1. Add contact")
    print("2. Search contact")
    print("3. Update contact")
    print("4. Delete contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter the contact name: ")
        phoneno = input("Enter the phone number: ")

        contacts[name] = phoneno

        print("Contact added successfully!")

    elif choice == "2":
        search_name = input("Enter contact name: ")
        if search_name in contacts:
            print("Phone number:", contacts[search_name])

        else:
            print("Contact not found")
    elif choice == "3":
        update_name = input("Enter contact name to update: ")
        if update_name in contacts:
            new_phone = input("Enter the updated phone number: ")
            contacts[update_name] = new_phone
            print("Contact updated successfully!")
        else:
            print("Contact not found")
    elif choice == "4":
        delete_name = input("Enter the contact name: ")
        if delete_name in contacts:
            del contacts[delete_name]
            print("Contact deleted successfully!")
        else:
            print("Contact not found")
    elif choice == "5":
        print("Exiting Contact Book...")
        break
