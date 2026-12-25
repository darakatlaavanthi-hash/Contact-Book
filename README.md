# Contact Book Pro

**Internship:** The Skybrisk - Python Development Interns  
**Batch:** 1 Month  
**Task:** Month 1 - Python Fundamentals  
**Project:** Command-Line Contact Book Application

## Project description

Contact Book Pro is a Python command-line application for managing contact
details. It stores contacts in a text file named `contacts.txt`, so saved
contacts remain available when the program is closed and reopened.

## Features

1. **Add Contact** - Save a name, phone number, and email address.
2. **View All Contacts** - Display all saved contacts.
3. **Search Contact** - Search using a full or partial name, or phone number.
4. **Update Contact** - Edit a contact by entering its current phone number.
5. **Delete Contact** - Delete a contact after confirmation.
6. **Total Contacts** - Display the number of saved contacts.
7. **Exit** - Close the application.

The required internship features (add, view, search, and text-file storage)
are included. Update, delete, count, and basic input validation are additional
features.

## Requirements

- Python 3
- Visual Studio Code or another Python editor
- No external libraries are required.

## How to run in Visual Studio Code

1. Extract the ZIP file.
2. Open the extracted `Contact_Book_Pro` folder in VS Code.
3. Select **Terminal > New Terminal**.
4. Run:

   ```powershell
   python contact_book.py
   ```

   If `python` does not work on your Windows setup, try:

   ```powershell
   py contact_book.py
   ```

## Contact file

The application creates `contacts.txt` when the first contact is saved.
Each contact is stored on one line in this format:

```text
Name|Phone|Email
```

Keep `contacts.txt` in the same folder as `contact_book.py`. Do not delete it
if you want to retain your saved contacts.

## Concepts used

- Variables and data types
- `input()` and `print()`
- `if`, `elif`, and `else`
- `while` and `for` loops
- Functions
- Lists and dictionaries
- File handling: reading and writing text files
- String methods and basic validation

## Testing checklist

- Add a contact with valid details.
- Try adding a duplicate phone number.
- View all contacts.
- Search by part of a name and by phone number.
- Update a contact.
- Delete a contact and test cancelling deletion.
- Check the total contact count.
- Close and reopen the program, then view contacts to confirm data remains.

## Privacy note

Use sample contact details while testing and when sharing screenshots. Do not
publish real personal phone numbers or email addresses in a public repository.
