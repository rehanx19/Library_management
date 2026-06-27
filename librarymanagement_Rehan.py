books = []
history_file = "transaction_history.txt"


def add_book():
    book_id = input("Enter book ID: ")
    title = input("Enter book title: ")
    author = input("Enter author name: ")

    book = {
        "id": book_id,
        "title": title,
        "author": author,
        "borrowed": False
    }

    books.append(book)
    print("Book added successfully!")


def show_books():
    if len(books) == 0:
        print("No books available.")
        return

    print("\nBook List")
    print("---------")
    for book in books:
        status = "Borrowed" if book["borrowed"] else "Available"
        print("ID:", book["id"])
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Status:", status)
        print()


def search_books():
    keyword = input("Enter title, author, or book ID to search: ").lower()
    found = False

    for book in books:
        if (keyword in book["id"].lower() or
                keyword in book["title"].lower() or
                keyword in book["author"].lower()):
            status = "Borrowed" if book["borrowed"] else "Available"
            print("\nBook found:")
            print("ID:", book["id"])
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Status:", status)
            found = True

    if not found:
        print("No matching book found.")


def save_transaction(message):
    file = open(history_file, "a")
    file.write(message + "\n")
    file.close()


def borrow_book():
    book_id = input("Enter book ID to borrow: ")

    for book in books:
        if book["id"] == book_id:
            if book["borrowed"]:
                print("This book is already borrowed.")
            else:
                book["borrowed"] = True
                print("Book borrowed successfully!")
                save_transaction("Borrowed book: " + book["title"] + " (ID: " + book["id"] + ")")
            return

    print("Book not found.")


def return_book():
    book_id = input("Enter book ID to return: ")

    for book in books:
        if book["id"] == book_id:
            if not book["borrowed"]:
                print("This book was not borrowed.")
            else:
                book["borrowed"] = False
                print("Book returned successfully!")
                save_transaction("Returned book: " + book["title"] + " (ID: " + book["id"] + ")")
            return

    print("Book not found.")


def show_menu():
    print("\nLibrary Management System")
    print("1. Add book")
    print("2. Show books")
    print("3. Search books")
    print("4. Borrow book")
    print("5. Return book")
    print("6. Exit")


while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        show_books()
    elif choice == "3":
        search_books()
    elif choice == "4":
        borrow_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        print("Thank you for using the Library Management System.")
        break
    else:
        print("Invalid choice. Please try again.")
