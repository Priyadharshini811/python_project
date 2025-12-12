import json
import os

CONTACTS_FILE = "contacts.json"

# Load contacts from file
def load_contacts():
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as file:
            return json.load(file)
    return []

# Save contacts to file
def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

# Add a new contact
def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })

    save_contacts(contacts)
    print("✔ Contact added successfully!\n")

# View all contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts found.\n")
        return

    print("\n----- CONTACT LIST -----")
    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. {contact['name']} - {contact['phone']} - {contact['email']}")
    print()

# Search contact
def search_contact(contacts):
    keyword = input("Enter name to search: ").lower()

    results = [c for c in contacts if keyword in c['name'].lower()]

    if results:
        print("\n--- Search Results ---")
        for contact in results:
            print(f"{contact['name']} - {contact['phone']} - {contact['email']}")
    else:
        print("No contact found!")
    print()

# Update contact
def update_contact(contacts):
    name = input("Enter the name of the contact to update: ").lower()

    for contact in contacts:
        if contact['name'].lower() == name:
            print("Leave blank to keep old value.\n")
            new_phone = input(f"New phone ({contact['phone']}): ") or contact['phone']
            new_email = input(f"New email ({contact['email']}): ") or contact['email']

            contact['phone'] = new_phone
            contact['email'] = new_email

            save_contacts(contacts)
            print("✔ Contact updated!\n")
            return

    print("Contact not found.\n")

# Delete contact
def delete_contact(contacts):
    name = input("Enter name to delete: ").lower()

    for contact in contacts:
        if contact['name'].lower() == name:
            contacts.remove(contact)
            save_contacts(contacts)
            print("✔ Contact deleted!\n")
            return

    print("Contact not found.\n")

# Main program menu
def main():
    contacts = load_contacts()

    while True:
        print("===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Thank you! Exiting...")
            break
        else:
            print("Invalid choice! Try again.\n")

if __name__ == "__main__":
    main()
