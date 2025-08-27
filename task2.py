# Internship Task 2: Simple Contact Book

CONTACTS_FILE = "contacts.txt"

def add_contact():
    """Function to add a new contact"""
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()

    # Save contact in file
    with open(CONTACTS_FILE, "a") as file:
        file.write(f"{name},{phone}\n")
    print(f"Contact saved: {name} - {phone}")

def view_contacts():
    """Function to view all contacts"""
    try:
        with open(CONTACTS_FILE, "r") as file:
            contacts = file.readlines()

        if not contacts:
            print("No contacts found.")
        else:
            print("\nContact List:")
            for i, line in enumerate(contacts, start=1):
                name, phone = line.strip().split(",")
                print(f"{i}. {name} - {phone}")
    except FileNotFoundError:
        print("No contacts file found. Add a contact first.")

def contact_book():
    """Main program loop"""
    while True:
        print("\n--- Contact Book Menu ---")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")

contact_book()
