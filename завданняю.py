import pickle


class Record:
    def __init__(self, name, phone):
        self.name = name
        self.phones = [phone]

    def add_phone(self, phone):
        self.phones.append(phone)

    def __str__(self):
        return f"{self.name}: {', '.join(self.phones)}"


class AddressBook(dict):
    def add_record(self, record):
        self[record.name] = record

    def find(self, name):
        return self.get(name)

    def delete(self, name):
        if name in self:
            del self[name]


def save_data(book, filename="addressbook.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(book, f)


def load_data(filename="addressbook.pkl"):
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()


def add_contact(args, book):
    name, phone = args
    record = book.find(name)

    if record:
        record.add_phone(phone)
    else:
        record = Record(name, phone)
        book.add_record(record)

    return "Contact added."


def show_all(book):
    if not book:
        return "Address book is empty."

    result = []
    for record in book.values():
        result.append(str(record))

    return "\n".join(result)


def find_contact(args, book):
    name = args[0]
    record = book.find(name)

    if record:
        return str(record)
    else:
        return "Contact not found."


def delete_contact(args, book):
    name = args[0]

    if book.find(name):
        book.delete(name)
        return "Contact deleted."
    else:
        return "Contact not found."


def parse_input(user_input):
    parts = user_input.split()
    command = parts[0].lower()
    args = parts[1:]
    return command, args


def main():
    book = load_data()

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter command: ")
        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            save_data(book)
            print("Good bye!")
            break

        elif command == "add":
            print(add_contact(args, book))

        elif command == "all":
            print(show_all(book))

        elif command == "find":
            print(find_contact(args, book))

        elif command == "delete":
            print(delete_contact(args, book))

        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
