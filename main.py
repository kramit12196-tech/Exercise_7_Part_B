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
from About import AboutWindow

class ContactsApp(QWidget):
    def __init__(self, db):
        super().__init__()
        self.db = db
        self.original_phone = None
        self.about_window = AboutWindow()
        self.initUI()

    def initUI(self):
        self.setObjectName("mainWindow")
        self.setWindowTitle("Contacts Manager")

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(24, 24, 24, 24)
        main_layout.setSpacing(12)

        header_layout = QHBoxLayout()
        header_layout.setSpacing(10)
        title_label = QLabel("Contacts Manager")
        title_label.setObjectName("titleLabel")
        self.about_button = QPushButton("About")
        self.about_button.setObjectName("aboutButton")
        self.about_button.clicked.connect(self.open_about)
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(self.about_button)
        main_layout.addLayout(header_layout)

        search_layout = QHBoxLayout()
        search_layout.setSpacing(10)
        search_label = QLabel("Search phone:")
        search_label.setObjectName("fieldLabel")
        self.search_phone_input = QLineEdit()
        self.load_button = QPushButton("Load")
        self.load_button.setObjectName("loadButton")
        self.load_button.clicked.connect(self.load_contact)
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_phone_input)
        search_layout.addWidget(self.load_button)
        main_layout.addLayout(search_layout)

        first_name_layout = QHBoxLayout()
        first_name_layout.setSpacing(10)
        first_name_label = QLabel("First name:")
        first_name_label.setObjectName("fieldLabel")
        self.first_name_input = QLineEdit()
        first_name_layout.addWidget(first_name_label)
        first_name_layout.addWidget(self.first_name_input)
        main_layout.addLayout(first_name_layout)

        last_name_layout = QHBoxLayout()
        last_name_layout.setSpacing(10)
        last_name_label = QLabel("Last name:")
        last_name_label.setObjectName("fieldLabel")
        self.last_name_input = QLineEdit()
        last_name_layout.addWidget(last_name_label)
        last_name_layout.addWidget(self.last_name_input)
        main_layout.addLayout(last_name_layout)

        phone_layout = QHBoxLayout()
        phone_layout.setSpacing(10)
        phone_label = QLabel("Phone:")
        phone_label.setObjectName("fieldLabel")
        self.phone_input = QLineEdit()
        phone_layout.addWidget(phone_label)
        phone_layout.addWidget(self.phone_input)
        main_layout.addLayout(phone_layout)

        age_layout = QHBoxLayout()
        age_layout.setSpacing(10)
        age_label = QLabel("Age (optional):")
        age_label.setObjectName("fieldLabel")
        self.age_input = QLineEdit()
        age_layout.addWidget(age_label)
        age_layout.addWidget(self.age_input)
        main_layout.addLayout(age_layout)

        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(10)
        self.add_button = QPushButton("Add contact")
        self.add_button.setObjectName("addButton")
        self.add_button.clicked.connect(self.add_contact)
        self.update_button = QPushButton("Update contact")
        self.update_button.setObjectName("updateButton")
        self.update_button.clicked.connect(self.update_contact)
        self.clear_button = QPushButton("Clear")
        self.clear_button.setObjectName("clearButton")
        self.clear_button.clicked.connect(self.clear_fields)
        buttons_layout.addWidget(self.add_button)
        buttons_layout.addWidget(self.update_button)
        buttons_layout.addWidget(self.clear_button)
        main_layout.addSpacing(4)
        main_layout.addLayout(buttons_layout)

        self.status_label = QLabel("")
        self.status_label.setObjectName("statusLabel")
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

    def open_about(self):
        self.about_window.show()

    def closeEvent(self, event):
        self.about_window.close()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    with open("style.qss", "r", encoding="utf-8") as file:
        app.setStyleSheet(file.read())
    db = Database()
    window = ContactsApp(db)
    window.show()
    exit_code = app.exec()
    db.close()
    sys.exit(exit_code)
