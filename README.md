# 📞 Contact Management System

## 📘 Project Overview
The **Contact Management System** is a Python-based console application developed as a **Week 3 project** focusing on **Functions and Dictionaries**.  
It allows users to store, manage, search, update, and delete contacts efficiently with proper validation and data persistence.

---

## 🎯 Objectives
- Practice Python functions and modular programming
- Use dictionaries to store structured data
- Perform CRUD (Create, Read, Update, Delete) operations
- Implement input validation and error handling
- Work with JSON and CSV files
- Create a user-friendly menu-driven program

---

## 🛠 Technologies Used
- Python 3
- JSON (data storage)
- CSV (data export)
- `re` module (validation)
- `datetime` module
- `unittest` (testing)

---

## 📂 Project Structure
week3-contact-manager/
│── contacts_manager.py
│── contacts_data.json
│── test_contacts.py
│── README.md
│── requirements.txt
│── .gitignore

yaml
Copy code

---

## ✨ Features
- ✅ Add new contacts with validation
- ✅ Search contacts using partial name matching
- ✅ Update existing contact details
- ✅ Delete contacts with confirmation
- ✅ View all saved contacts
- ✅ Automatically save contacts to JSON
- ✅ Load contacts on startup
- ✅ Export contacts to CSV
- ✅ View contact statistics
- ✅ Phone number and email validation
- ✅ Error handling for invalid input

---

## ▶️ How to Run the Project

### 1️⃣ Navigate to the project folder
```bash
cd week3-contact-manager
2️⃣ (Optional) Install requirements
bash
Copy code
pip install -r requirements.txt
3️⃣ Run the application
bash
Copy code
python contacts_manager.py
4️⃣ Run unit tests
bash
Copy code
python test_contacts.py
🧱 Data Structure
Contacts are stored as a dictionary:

python
Copy code
contacts = {
    "John Doe": {
        "phone": "1234567890",
        "email": "john@example.com",
        "group": "Friends",
        "created": "2025-01-01T10:00:00",
        "updated": "2025-01-01T10:00:00"
    }
}
📊 Sample Menu
markdown
Copy code
=======================================
     CONTACT MANAGEMENT SYSTEM
=======================================
1. Add Contact
2. Find Contact
3. Edit Contact
4. Remove Contact
5. Show All Contacts
6. Export Contacts to CSV
7. Contact Statistics
8. Exit
📈 Sample Output
yaml
Copy code
[ Add Contact ]
Name: John Doe
Phone: +1 (234) 567-8900
Email: john@example.com
Group: Friends
✅ John Doe added.

Total Contacts: 1
👤 John Doe
📞 12345678900
👥 Friends
🧪 Testing
Unit tests are written using the unittest module to validate:

Phone number validation

Email format validation

Run tests using:

bash
Copy code
python test_contacts.py
📚 What I Learned
Creating reusable functions

Using dictionaries for structured data

Input validation using regular expressions

File handling with JSON and CSV

Writing unit tests

Handling user errors gracefully

Building menu-driven applications

🚧 Challenges & Solutions
Challenge: Duplicate contact names
Solution: Prevented duplicate entries during creation

Challenge: Phone number format variations
Solution: Removed non-digit characters before validation

Challenge: Data persistence
Solution: Used JSON file handling with error checks

✅ Conclusion
This project strengthened my understanding of Python fundamentals, especially functions, dictionaries, file handling, and validation. It demonstrates a complete, working contact management system with real-world use cases.