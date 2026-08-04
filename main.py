phone_book = [
    {
        "name": "Adeiga Precious",
        "phone_number": "08031234567",
        "favorite": True,
    },
    {
        "name": "John Doe",
        "phone_number": "08123456789",
        "favorite": False,
    },
    {
        "name": "Sarah Johnson",
        "phone_number": "07098765432",
        "favorite": True,
    },
    {
        "name": "Michael Brown",
        "phone_number": "09012345678",
        "favorite": False,
    },
    {
        "name": "Grace Williams",
        "phone_number": "08087654321",
        "favorite": True,
    },
    {
        "name": "David Smith",
        "phone_number": "08111222333",
        "favorite": False,
    },
    {
        "name": "Esther Daniel",
        "phone_number": "07044556677",
        "favorite": False,
    },
    {
        "name": "Samuel James",
        "phone_number": "09099887766",
        "favorite": True,
    },
    {
        "name": "Blessing Okafor",
        "phone_number": "08155667788",
        "favorite": False,
    },
    {
        "name": "Daniel Wilson",
        "phone_number": "08022334455",
        "favorite": True,
    },
]


def add_contact(name, phone_number, favorite):
    new_contact = {"name": name, "phone_number": phone_number, "favorite": favorite}

    phone_book.append(new_contact)


def view_contacts():
    print("===================== PHONEBOOK =====================")
    print(f"{'NAME':<25}{'PHONE NUMBER':<18}{'FAVORITE'}")
    for contact in phone_book:
        print(
            f"{contact['name']:<25}{contact['phone_number']:<18}{contact['favorite']}"
        )


def update_contact(phone_number, new_phone_number):
    for contact in phone_book:
        if contact["phone_number"] == phone_number:
            contact["phone_number"] = new_phone_number
            return True

    return False


def delete_contact(phone_number):
    for contact in phone_book:
        if contact["phone_number"] == phone_number:
            phone_book.remove(contact)
            return True

    return False


def search_contact(name):
    for contact in phone_book:
        if contact["name"] == name:
            return f"Name: {contact['name']}\nPhone Number: {contact['phone_number']}\nFavorite: {contact['favorite']}"

    return "Contact not found"


def mark_favorite(phone_number):
    for contact in phone_book:
        if contact["phone_number"] == phone_number:
            if contact["favorite"] == False:
                contact["favorite"] = True
                return "Contact added to favorites"

            else:
                return "Contact already in favorites"

    return "Contact not found"


def unmark_favorite(phone_number):
    for contact in phone_book:
        if contact["phone_number"] == phone_number:
            if contact["favorite"] == True:
                contact["favorite"] = False
                return "Contact removed from favorites"

            else:
                return "Contact not in favorites"

    return "Contact not found"


def main():
    while True:
        print("""========= PHONEBOOK =========

    1. Add Contact
    2. View Contacts
    3. Update Contact
    4. Delete Contact
    5. Search Contact
    6. Mark Favorite
    7. Unmark Favorite
    8. Exit
                """)

        choice = int(input("Enter your choice: "))

        if choice == 1:
            name = input("Name ").title()
            phone_number = input("Phone Number ")
            favorite = bool(input("Favorite "))

            add_contact(name, phone_number, favorite)

            print("Contact added successfully")

        elif choice == 2:
            view_contacts()

        elif choice == 3:
            phone_number = input("Phone Number ")
            new_phone_number = input("New Phone Number ")

            if update_contact(phone_number, new_phone_number):
                print("Contact updated successfully")

            else:
                print("Contact not found")

        elif choice == 4:
            phone_number = input("Phone Number ")

            if delete_contact(phone_number):
                print("Contact deleted successfully")

            else:
                print("Contact not found")

        elif choice == 5:
            name = input("Name ").title()

            print(search_contact(name))

        elif choice == 6:
            phone_number = input("Phone Number ")

            print(mark_favorite(phone_number))

        elif choice == 7:
            phone_number = input("Phone Number ")

            print(unmark_favorite(phone_number))

        elif choice == 8:
            break

        else:
            print("Invalid option")


main()
