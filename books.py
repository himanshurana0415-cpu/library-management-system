library_books = []


def add_books():
    name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")

    book = {
        "name": name,
        "author": author
    }

    library_books.append(book)
    print("Book Added Successfully!")


def show_books():
    if not library_books:
        print("No Books Available")
    else:
        print("\nAvailable Books:")
        for book in library_books:
            print(f"{book['name']} | Author: {book['author']}")


def issue_books():
    show_books()
    name = input("Enter Book Name to Issue: ")

    for book in library_books:
        if book["name"] == name:
            library_books.remove(book)
            print("Book Issued Successfully!")
            return

    print("Book not available")


def return_books():
    name = input("Enter Book Name to Return: ")
    author = input("Enter Author Name: ")

    book = {
        "name": name,
        "author": author
    }

    library_books.append(book)
    print("Book Returned Successfully!")
