class Contact:
    def __init__(self, first_name, last_name, phone, address, email):
        self.first_name = first_name
        self.last_name = last_name
        self.phone = phone
        self.address = address
        self.email = email

    def __str__(self):
        return f"{self.first_name} {self.last_name} | {self.phone} | {self.email}"


class ContactBook:
    def __init__(self):
        self.contacts = []

    def add_contact(self):
        print("\n--- Add New Contact ---")
        fn = input("First Name: ")
        ln = input("Last Name: ")
        ph = input("Phone Number: ")
        ad = input("Address: ")
        em = input("Email: ")

        new_person = Contact(fn, ln, ph, ad, em)
        self.contacts.append(new_person)
        print("Contact saved successfully!")

    def display_all(self):
        if not self.contacts:
            print("Your contact book is empty.")
        for i, c in enumerate(self.contacts, 1):
            print(f"{i}. {c}")

# Main execution loop


def main():
    my_book = ContactBook()
    while True:
        print("\n1. Add Contact\n2. View Contacts\n3. Exit")
        choice = input("Choose an option: ")
        if choice == '1':
            my_book.add_contact()
        elif choice == '2':
            my_book.display_all()
        elif choice == '3':
            break


if __name__ == "__main__":
    main()
