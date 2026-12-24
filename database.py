import sqlite3


class Database:
    def __init__(self):
        self.con = sqlite3.connect("contacts.db")

    def get_contact(self, phone):
        cur = self.con.execute("SELECT * FROM Contacts WHERE phone = ?", (phone,))
        return cur.fetchone()

    def contact_exists(self, phone):
        return self.get_contact(phone) is not None

    def close(self):
        self.con.close()