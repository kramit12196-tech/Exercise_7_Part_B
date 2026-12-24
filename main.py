import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)
from database import Database


class ContactsApp(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.original_phone = None
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Contacts Manager")

        main_layout = QVBoxLayout()

        search_layout = QHBoxLayout()
        search_label = QLabel("Search phone:")
        self.search_phone_input = QLineEdit()
        self.load_button = QPushButton("Load")
        self.load_button.clicked.connect(self.load_contact)
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_phone_input)
        search_layout.addWidget(self.load_button)
        main_layout.addLayout(search_layout)

        first_name_layout = QHBoxLayout()
        first_name_label = QLabel("First name:")
        self.first_name_input = QLineEdit()
        first_name_layout.addWidget(first_name_label)
        first_name_layout.addWidget(self.first_name_input)
        main_layout.addLayout(first_name_layout)

        last_name_layout = QHBoxLayout()
        last_name_label = QLabel("Last name:")
        self.last_name_input = QLineEdit()
        last_name_layout.addWidget(last_name_label)
        last_name_layout.addWidget(self.last_name_input)
        main_layout.addLayout(last_name_layout)

        phone_layout = QHBoxLayout()
        phone_label = QLabel("Phone:")
        self.phone_input = QLineEdit()
        phone_layout.addWidget(phone_label)
        phone_layout.addWidget(self.phone_input)
        main_layout.addLayout(phone_layout)

        age_layout = QHBoxLayout()
        age_label = QLabel("Age (optional):")
        self.age_input = QLineEdit()
        age_layout.addWidget(age_label)
        age_layout.addWidget(self.age_input)
        main_layout.addLayout(age_layout)

        buttons_layout = QHBoxLayout()
        self.add_button = QPushButton("Add contact")
        self.add_button.clicked.connect(self.add_contact)
        self.update_button = QPushButton("Update contact")
        self.update_button.clicked.connect(self.update_contact)
        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.clear_fields)
        buttons_layout.addWidget(self.add_button)
        buttons_layout.addWidget(self.update_button)
        buttons_layout.addWidget(self.clear_button)
        main_layout.addLayout(buttons_layout)

        self.status_label = QLabel("")
        main_layout.addWidget(self.status_label)

        self.setLayout(main_layout)

    def load_contact(self):
        phone = self.search_phone_input.text().strip()
        if not phone:
            self.first_name_input.clear()
            self.last_name_input.clear()
            self.phone_input.clear()
            self.age_input.clear()
            self.original_phone = None
            self.status_label.setText("Please enter a phone number to search.")
            return

        contact = self.db.get_contact(phone)
        if contact is not None:
            _, first_name, last_name, contact_phone, age = contact
            self.first_name_input.setText(first_name or "")
            self.last_name_input.setText(last_name or "")
            self.phone_input.setText(contact_phone or "")
            if age is None:
                self.age_input.clear()
            else:
                self.age_input.setText(str(age))
            self.original_phone = contact_phone
            self.status_label.setText("Contact loaded.")
        else:
            self.first_name_input.clear()
            self.last_name_input.clear()
            self.phone_input.clear()
            self.age_input.clear()
            self.original_phone = None
            self.status_label.setText("Contact not found.")

    def add_contact(self):
        first_name = self.first_name_input.text().strip()
        last_name = self.last_name_input.text().strip()
        phone = self.phone_input.text().strip()
        age_text = self.age_input.text().strip()

        if not first_name or not last_name or not phone:
            self.status_label.setText("First name, last name, and phone are required.")
            return

        if age_text == "":
            age = None
        else:
            try:
                age = int(age_text)
            except ValueError:
                self.status_label.setText("Age must be a non-negative integer.")
                return
            if age < 0:
                self.status_label.setText("Age must be a non-negative integer.")
                return

        if self.db.add_contact(first_name, last_name, phone, age):
            self.original_phone = None
            self.status_label.setText("Contact added successfully.")
        else:
            self.status_label.setText("Phone number already exists.")

    def update_contact(self):
        if self.original_phone is None:
            self.status_label.setText("Please load a contact first.")
            return

        first_name = self.first_name_input.text().strip()
        last_name = self.last_name_input.text().strip()
        phone = self.phone_input.text().strip()
        age_text = self.age_input.text().strip()

        if not first_name or not last_name or not phone:
            self.status_label.setText("First name, last name, and phone are required.")
            return

        if age_text == "":
            age = None
        else:
            try:
                age = int(age_text)
            except ValueError:
                self.status_label.setText("Age must be a non-negative integer.")
                return
            if age < 0:
                self.status_label.setText("Age must be a non-negative integer.")
                return

        if self.db.update_contact(self.original_phone, first_name, last_name, phone, age):
            self.original_phone = phone
            self.search_phone_input.setText(phone)
            self.status_label.setText("Contact updated successfully.")
        else:
            self.status_label.setText("Could not update contact. Phone number may already exist.")

    def clear_fields(self):
        self.search_phone_input.clear()
        self.first_name_input.clear()
        self.last_name_input.clear()
        self.phone_input.clear()
        self.age_input.clear()
        self.original_phone = None
        self.status_label.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    db = Database()
    window = ContactsApp(db)
    window.show()
    exit_code = app.exec()
    db.close()
    sys.exit(exit_code)
