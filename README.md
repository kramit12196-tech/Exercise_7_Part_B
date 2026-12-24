# Exercise 7 – SQL (Contacts Manager)

A desktop Contacts Manager application built with Python, PySide6, and SQLite (`sqlite3`).

## Features

- **Load**: Search for an existing contact by phone number and display its details (first name, last name, phone, and optional age).
- **Add contact**: Add a new contact to the database with input validation (required name and phone fields, optional non-negative integer age) and duplicate phone number prevention.
- **Update contact**: Update the details of a loaded contact, including safely changing the phone number while preventing duplicates.
- **Clear**: Clear all search/input fields, reset the loaded contact state, and clear the status message.
- **About**: Open the developer About window. Closing the main window automatically closes the About window as well.

## Setup & Running

1. Copy the course-provided `contacts.db` file into the project root directory (next to `main.py`).
2. *(Optional)* Place a `profile.png` image in the project root directory to display a profile photo in the About window. This file is optional and is not published in the repository.
3. Run the application with `uv`:

```bash
uv run python main.py
```
