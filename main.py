from database import Database

db = Database()

phone = input("Enter phone number: ")

print(db.contact_exists(phone))
print(db.get_contact(phone))

db.close()