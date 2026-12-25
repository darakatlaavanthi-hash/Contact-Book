# Contact Book Pro – Python Project

**Internship Organization:** The Skybrisk  
**Internship Role:** Python Development Intern  
**Duration:** 1 Month  
**Task:** Month 1 – Python Fundamentals  
**Project Title:** Command-Line Contact Book Application

---

## 1. Project Overview

Contact Book Pro is a Python-based command-line application designed to manage contact information easily.

This application allows users to add, view, search, update, and delete contacts. All contact details are stored in a text file (`contacts.txt`) using Python file handling.

The application helps demonstrate basic Python programming concepts through a practical project.

## 2. Project Objectives

- Understand Python fundamentals.
- Practice variables and data types.
- Implement conditional statements and loops.
- Learn functions and user input/output.
- Understand file handling.
- Develop a simple contact management application.

## 3. Features

1. **Add Contact:** Add a new contact with name, phone number, and email.
2. **View All Contacts:** Display all saved contact details.
3. **Search Contact:** Search contacts using a name or phone number.
4. **Update Contact:** Modify existing contact information.
5. **Delete Contact:** Delete unwanted contacts after confirmation.
6. **Total Contacts:** Display the total number of saved contacts.
7. **Exit:** Close the application safely.

## 4. Technologies Used

- Programming Language: Python 3
- Code Editor: Visual Studio Code
- Storage: Text File
- File Handling: Python File Handling

## 5. Project Folder Structure

```text
Contact_Book_Pro/
│
├── contact_book.py
├── contacts.txt
└── README.md
```

## 6. Installation and Execution

### Step 1: Install Python

Download and install Python 3 from:

https://www.python.org/downloads/

Verify the installation:

```powershell
python --version
```

Alternatively:

```powershell
py --version
```

### Step 2: Open Visual Studio Code

Open Visual Studio Code and select:

File → Open Folder

Choose the extracted `Contact_Book_Pro` project folder.

### Step 3: Open Terminal

Select:

Terminal → New Terminal

### Step 4: Check Current Directory

```powershell
pwd
```

This command displays the current working directory.

### Step 5: List Files and Folders

```powershell
dir
```

This command displays the files and folders in the current directory.

### Step 6: Navigate to Project Folder (If Required)

```powershell
cd Contact_Book_Pro
```

Use this command only when you are in the parent directory and the project folder is inside it.

### Step 7: Verify Project Files

```powershell
dir
```

Make sure the following files are available:

- contact_book.py
- contacts.txt
- README.md

### Step 8: Run the Application

Execute the following command:

```powershell
python contact_book.py
```

Alternatively, use:

```powershell
py contact_book.py
```

## 7. Application Menu

```text
======================================
          CONTACT BOOK PRO
======================================

1. Add Contact
2. View All Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Total Contacts
7. Exit

======================================
Enter your choice (1-7):
```

## 8. File Handling and Data Storage

The application uses a text file named `contacts.txt` to store contact information.

Each contact is stored in the following format:

```text
Name|Phone|Email
```

The application automatically creates the file when the first contact is saved, if it does not already exist.

Saved contacts remain available even after closing and reopening the application.

## 9. Python Concepts Implemented

- Variables and Data Types
- Arithmetic and String Operations
- Conditional Statements (if, elif, else)
- Loops (for and while)
- Functions
- Input and Output (input() and print())
- Lists and Dictionaries
- File Handling (Reading and Writing)
- Basic Input Validation

## 10. Testing

The following operations should be tested:

- Add a new contact.
- View all saved contacts.
- Search by name.
- Search by phone number.
- Update an existing contact.
- Delete a contact.
- Check the total contact count.
- Test invalid menu options.
- Restart the application and verify saved contacts.

## 11. How to Upload to GitHub

1. Sign in to GitHub.
2. Create a new repository named `Contact-Book-Pro`.
3. Upload `contact_book.py`, `contacts.txt`, and `README.md`.
4. Commit the changes.
5. Copy the repository URL.
6. Submit the GitHub repository link in Google Classroom.

## 12. Conclusion

Contact Book Pro is a practical implementation of Python fundamentals and file handling. It provides an easy way to manage contact information through a command-line interface.

This project demonstrates the use of basic programming concepts in developing a useful real-world application.

---

**Project Developed For:** The Skybrisk Python Development Internship  
**Month:** 1 – Python Fundamentals
