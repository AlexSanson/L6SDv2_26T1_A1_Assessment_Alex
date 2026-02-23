"""Week 2 Day 4 exercises."""
from define import clear

class ContactBook:
    def __init__(self):
        self.contacts = {}

    def add(self, name, phone, email):
        # Add new vendor to contact book.
        self.contacts[name] = {
            "Phone": phone,
            "Email": email,
        }
        print(f"Vendor '{name}' added successfully.")

    def get(self, name):
        # Retrieve vendor details by name.
        vendor = self.contacts.get(name)
        if vendor:
            return vendor
        else:
            print(f"Vendor '{name}' not found.")
            return None

    def remove(self, name):
        # Remove a vendor from the contact book.
        if name in self.contacts:
            del self.contacts[name]
            print(f"Vendor '{name}' removed successfully.")
        else:
            print(f"Vendor '{name}' not found.")

    def update(self, name, **updated_details):
        # Update vendor details.
        if name in self.contacts:
            self.contacts[name].update(updated_details)
            print(f"Vendor '{name}' updated successfully.")
        else:
            print(f"Vendor '{name}' not found.")

    def menu(self):
        # Display the menu for user interaction.
        clear()
        while True:
            print("\nContact Book Menu:")
            print("1. Add Vendor")
            print("2. Get Vendor")
            print("3. Remove Vendor")
            print("4. Update Vendor")
            print("5. List All Vendors")
            print("6. Exit")
            choice = input("Select an option (1-6): ")

            if choice == '1':
                name = input("Enter vendor name: ")
                phone = input("Enter phone number: ")
                email = input("Enter email address: ")
                self.add(name, phone, email)
            elif choice == '2':
                name = input("Enter vendor name to retrieve: ")
                vendor = self.get(name)
                if vendor:
                    print(f"Details for '{name}': {vendor}")
            elif choice == '3':
                name = input("Enter vendor name to remove: ")
                self.remove(name)
            elif choice == '4':
                name = input("Enter vendor name to update: ")
                phone = input("Enter new phone number (Press ENTER to skip): ")
                email = input("Enter new email address (Press ENTER to skip): ")
                updated_details = {}
                if phone:
                    updated_details["Phone"] = phone
                if email:
                    updated_details["Email"] = email
                self.update(name, **updated_details)
            elif choice == '5':
                if self.contacts:
                    print("All Vendors:")
                    for name, details in self.contacts.items():
                        print(f"{name}: {details}")
                else:
                    print("No vendors in the contact book.")
            elif choice == '6':
                print("Exiting Contact Book.")
                break
            else:
                print("Invalid option. Please select a number between 1 and 6.")
            

ContactBook().menu()
            