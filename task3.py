# Build a contact book or a mini journal that saves to a file
import csv

FILENAME = "contacts.csv"

def add_contact(name, phone, email):
    try:
        with open(FILENAME, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([name, phone, email])
        print("✅ Contact saved successfully.")
    except Exception as e:
        print("⚠️ Error saving contact:", e)

def view_contacts():
    try:
        with open(FILENAME, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("⚠️ No contacts found yet.")
    finally:
        print("📂 Done reading contacts.\n")

# Example run
add_contact("Alice", "1234567890", "alice@mail.com")
view_contacts()
