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


class ContactsApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Contacts Manager")

        main_layout = QVBoxLayout()

        search_layout = QHBoxLayout()
        search_label = QLabel("Search phone:")
        self.search_phone_input = QLineEdit()
        self.load_button = QPushButton("Load")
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
        self.update_button = QPushButton("Update contact")
        self.clear_button = QPushButton("Clear")
        buttons_layout.addWidget(self.add_button)
        buttons_layout.addWidget(self.update_button)
        buttons_layout.addWidget(self.clear_button)
        main_layout.addLayout(buttons_layout)

        self.status_label = QLabel("")
        main_layout.addWidget(self.status_label)

        self.setLayout(main_layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ContactsApp()
    window.show()
    sys.exit(app.exec())
