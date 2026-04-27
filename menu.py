from books import add_books, show_books, issue_books, return_books


def library():
    while True:
        print("\n1. Add Book")
        print("2. Show Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_books()
        elif choice == "2":
            show_books()
        elif choice == "3":
            issue_books()
        elif choice == "4":
            return_books()
        elif choice == "5":
            print("Thank You!")
            break
        else:
            print("Invalid Choice")
