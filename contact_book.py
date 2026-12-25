"""
CONTACT BOOK PRO
The Skybrisk - Python Development Internship
Month 1: Python Fundamentals

Features:
1. Add Contact
2. View All Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Total Contacts
7. Exit

Contact details are stored in contacts.txt in the same folder.
"""

from pathlib import Path
import re

CONTACTS_FILE = Path(__file__).with_name("contacts.txt")


def load_contacts():
    """Load contacts from the text file."""
    contacts = []

    if not CONTACTS_FILE.exists():
        return contacts

    with CONTACTS_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith("#"):
                continue

            parts = line.split("|")
            if len(parts) == 3:
                name, phone, email = parts
                contacts.append({
                    "name": name,
                    "phone": phone,
                    "email": email
                })

    return contacts


def save_contacts(contacts):
    """Save all contacts to the text file."""
    with CONTACTS_FILE.open("w", encoding="utf-8") as file:
        for contact in contacts:
            file.write(
                f"{contact['name']}|{contact['phone']}|{contact['email']}\n"
            )


def get_contact_details():
    """Collect and validate contact details from the user."""
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip()

    if not name or not phone or not email:
        print("Error: All fields are required.")
        return None

    if "|" in name or "|" in phone or "|" in email:
        print("Error: Please do not use the | character.")
        return None

    # Accept 10 to 15 digits, allowing spaces, +, and hyphens.
    phone_digits = re.sub(r"[\s+\-]", "", phone)
    if not phone_digits.isdigit() or not 10 <= len(phone_digits) <= 15:
        print("Error: Enter a valid phone number (10 to 15 digits).")
        return None

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        print("Error: Enter a valid email address.")
        return None

    return {"name": name, "phone": phone, "email": email}


def add_contact():
    """Add a new contact."""
    print("\n--- Add Contact ---")
    new_contact = get_contact_details()

    if new_contact is None:
        return

    contacts = load_contacts()

    if any(c["phone"] == new_contact["phone"] for c in contacts):
        print("A contact with this phone number already exists.")
        return

    contacts.append(new_contact)
    save_contacts(contacts)
    print("Contact added successfully!")


def display_contact(contact, number=None):
    """Display one contact neatly."""
    if number is not None:
        print(f"\nContact {number}")
    print(f"Name : {contact['name']}")
    print(f"Phone: {contact['phone']}")
    print(f"Email: {contact['email']}")


def view_contacts():
    """Display all saved contacts."""
    print("\n--- All Contacts ---")
    contacts = load_contacts()

    if not contacts:
        print("No contacts found. Please add a contact first.")
        return

    for number, contact in enumerate(contacts, start=1):
        display_contact(contact, number)

    print(f"\nTotal displayed: {len(contacts)}")


def find_matching_contacts(search_term, contacts):
    """Find contacts by partial name or phone number."""
    return [
        contact for contact in contacts
        if search_term.casefold() in contact["name"].casefold()
        or search_term in contact["phone"]
    ]


def search_contact():
    """Search contacts by name or phone number."""
    print("\n--- Search Contact ---")
    search_term = input("Enter a name or phone number: ").strip()

    if not search_term:
        print("Please enter a search term.")
        return

    matches = find_matching_contacts(search_term, load_contacts())

    if not matches:
        print("No matching contact found.")
        return

    print(f"\nFound {len(matches)} matching contact(s):")
    for number, contact in enumerate(matches, start=1):
        display_contact(contact, number)


def update_contact():
    """Update an existing contact using its current phone number."""
    print("\n--- Update Contact ---")
    old_phone = input("Enter the phone number of the contact to update: ").strip()
    contacts = load_contacts()

    index = next(
        (i for i, contact in enumerate(contacts)
         if contact["phone"] == old_phone),
        None
    )

    if index is None:
        print("Contact not found.")
        return

    print("\nCurrent contact details:")
    display_contact(contacts[index])

    print("\nEnter the new details:")
    updated_contact = get_contact_details()

    if updated_contact is None:
        print("Contact was not updated.")
        return

    for i, contact in enumerate(contacts):
        if i != index and contact["phone"] == updated_contact["phone"]:
            print("Another contact already uses this phone number.")
            return

    contacts[index] = updated_contact
    save_contacts(contacts)
    print("Contact updated successfully!")


def delete_contact():
    """Delete a contact after asking for confirmation."""
    print("\n--- Delete Contact ---")
    phone = input("Enter the phone number of the contact to delete: ").strip()
    contacts = load_contacts()

    index = next(
        (i for i, contact in enumerate(contacts)
         if contact["phone"] == phone),
        None
    )

    if index is None:
        print("Contact not found.")
        return

    print("\nContact selected for deletion:")
    display_contact(contacts[index])

    confirm = input("Are you sure you want to delete this contact? (y/n): ")
    if confirm.strip().casefold() == "y":
        del contacts[index]
        save_contacts(contacts)
        print("Contact deleted successfully!")
    else:
        print("Deletion cancelled.")


def show_total_contacts():
    """Display the number of saved contacts."""
    total = len(load_contacts())
    print(f"\nTotal contacts saved: {total}")


def main():
    """Run the Contact Book Pro menu."""
    print("=" * 38)
    print("          CONTACT BOOK PRO")
    print("=" * 38)

    while True:
        print("\n1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Total Contacts")
        print("7. Exit")
        print("=" * 38)

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            show_total_contacts()
        elif choice == "7":
            print("Thank you for using Contact Book Pro. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
