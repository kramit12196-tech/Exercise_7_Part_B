import sqlite3


class Database:
    def __init__(self):
        self.con = sqlite3.connect("contacts.db")

    def get_contact(self, phone):
        cur = self.con.execute("SELECT * FROM Contacts WHERE phone = ?", (phone,))
        return cur.fetchone()

    def contact_exists(self, phone):
        return self.get_contact(phone) is not None

    def add_contact(self, first_name, last_name, phone, age=None):
        if self.contact_exists(phone):
            return False
        self.con.execute(
            "INSERT INTO Contacts (first_name, last_name, phone, age) VALUES (?, ?, ?, ?)",
            (first_name, last_name, phone, age),
        )
        self.con.commit()
        return True

    def update_contact(self, original_phone, first_name, last_name, phone, age=None):
        if not self.contact_exists(original_phone):
            return False
        if phone != original_phone and self.contact_exists(phone):
            return False
        self.con.execute(
            "UPDATE Contacts SET first_name = ?, last_name = ?, phone = ?, age = ? WHERE phone = ?",
            (first_name, last_name, phone, age, original_phone),
        )
        self.con.commit()
        return True

    def close(self):
        self.con.close()