# Contact Management System
# Week 3 Project - Functions & Dictionaries

import json
import re
import csv
import os
from datetime import datetime

DATA_FILE = "contacts_data.json"

# ---------------- UI FUNCTIONS ----------------

def show_title():
    print("=" * 55)
    print("        CONTACT MANAGEMENT SYSTEM")
    print("=" * 55)

def show_menu():
    options = [
        "1. Add Contact",
        "2. Find Contact",
        "3. Edit Contact",
        "4. Remove Contact",
        "5. Show All Contacts",
        "6. Export Contacts to CSV",
        "7. Contact Statistics",
        "8. Exit"
    ]
    print("\n--- MAIN MENU ---")
    for option in options:
        print(option)

# ---------------- VALIDATION ----------------

def check_phone(number):
    digits_only = re.sub(r"\D", "", number)
    return (10 <= len(digits_only) <= 15), digits_only

def check_email(email):
    regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(regex, email) is not None

# ---------------- STORAGE ----------------

def read_contacts():
    if not os.path.isfile(DATA_FILE):
        print("✅ No saved contacts found. Starting new contact book.\n")
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def write_contacts(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)
    print("💾 Contacts saved successfully")

# ---------------- CORE FEATURES ----------------

def create_contact(book):
    print("\n[ Add Contact ]")

    name = input("Name: ").strip()
    if not name or name in book:
        print("❌ Invalid or duplicate name.")
        return book

    phone_ok, phone = check_phone(input("Phone: "))
    if not phone_ok:
        print("❌ Invalid phone number.")
        return book

    email = input("Email (optional): ").strip()
    if email and not check_email(email):
        print("❌ Invalid email.")
        return book

    book[name] = {
        "phone": phone,
        "email": email or None,
        "group": input("Group (Friends/Work/Family): ") or "Other",
        "created": datetime.now().isoformat(),
        "updated": datetime.now().isoformat()
    }

    print(f"✅ {name} added.")
    write_contacts(book)
    return book

def find_contact(book):
    keyword = input("Search name: ").lower()
    matches = [c for c in book if keyword in c.lower()]

    if not matches:
        print("No matching contacts.")
        return

    for i, name in enumerate(matches, 1):
        info = book[name]
        print(f"\n{i}. {name}")
        print(f"📞 {info['phone']}")
        if info["email"]:
            print(f"📧 {info['email']}")
        print(f"👥 {info['group']}")

def edit_contact(book):
    name = input("Contact to update: ").strip()
    if name not in book:
        print("Contact not found.")
        return book

    phone = input("New phone (Enter to skip): ").strip()
    if phone:
        ok, cleaned = check_phone(phone)
        if ok:
            book[name]["phone"] = cleaned

    email = input("New email (Enter to skip): ").strip()
    if email and check_email(email):
        book[name]["email"] = email

    book[name]["updated"] = datetime.now().isoformat()
    print("✅ Contact updated.")
    write_contacts(book)
    return book

def remove_contact(book):
    name = input("Delete which contact?: ").strip()
    if name in book and input("Confirm (y/n): ").lower() == "y":
        del book[name]
        print("🗑 Contact deleted.")
        write_contacts(book)
    return book

def list_contacts(book):
    if not book:
        print("No contacts available.")
        return

    print(f"\nTotal Contacts: {len(book)}")
    for name, info in book.items():
        print("-" * 40)
        print(f"👤 {name}")
        print(f"📞 {info['phone']}")
        print(f"👥 {info['group']}")

# ---------------- EXTRA ----------------

def export_csv(book):
    with open("contacts.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Phone", "Email", "Group"])
        for name, info in book.items():
            writer.writerow([name, info["phone"], info["email"], info["group"]])
    print("📁 Exported to contacts.csv")

def show_stats(book):
    print("\n--- Statistics ---")
    print("Total:", len(book))

    summary = {}
    for c in book.values():
        summary[c["group"]] = summary.get(c["group"], 0) + 1

    for group, count in summary.items():
        print(f"{group}: {count}")

# ---------------- PROGRAM LOOP ----------------

def run():
    show_title()
    contacts = read_contacts()

    actions = {
        "1": create_contact,
        "2": find_contact,
        "3": edit_contact,
        "4": remove_contact,
        "5": list_contacts,
        "6": export_csv,
        "7": show_stats
    }

    while True:
        show_menu()
        choice = input("Choose (1-8): ").strip()

        if choice == "8":
            write_contacts(contacts)
            print("\nThank you for using Contact Management System!")
            break

        action = actions.get(choice)
        if action:
            result = action(contacts)
            if result is not None:
                contacts = result
        else:
            print("❌ Invalid option")

# ---------------- START ----------------

if __name__ == "__main__":
    run()
