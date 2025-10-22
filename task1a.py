class Member:
    def __init__(self, name, member_id):
        self.__name = name
        self.__member_id = member_id
        self.__borrowed_books = []

    def get_name(self):
        return self.__name

    def set_name(self, new_name):
        if new_name.strip() != "":
            self.__name = new_name
        else:
            print("Error: Name cannot be empty.")

    def borrow_book(self, book_name):
        if book_name not in self.__borrowed_books:
            self.__borrowed_books.append(book_name)
            print(f"'{book_name}' has been borrowed.")
        else:
            print(f"'{book_name}' is already borrowed.")

    def return_book(self, book_name):
        if book_name in self.__borrowed_books:
            self.__borrowed_books.remove(book_name)
            print(f"'{book_name}' has been returned.")
        else:
            print(f"'{book_name}' was not borrowed.")

    def show_info(self):
        print("\n=== Member Information ===")
        print(f"Name: {self.__name}")
        print(f"Member ID: {self.__member_id}")
        if self.__borrowed_books:
            print("Borrowed Books:", ", ".join(self.__borrowed_books))
        else:
            print("No borrowed books yet.")

    def get_borrowed_books(self):
        return self.__borrowed_books.copy()


print("=== Library Membership System ===")

name = input("Enter member name: ")
member_id = input("Enter member ID: ")
member = Member(name, member_id)

while True:
    print("\nOptions:")
    print("1. Borrow a book")
    print("2. Return a book")
    print("3. View member info")
    print("4. Change member name")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book = input("Enter book name to borrow: ")
        member.borrow_book(book)

    elif choice == "2":
        book = input("Enter book name to return: ")
        member.return_book(book)

    elif choice == "3":
        member.show_info()

    elif choice == "4":
        new_name = input("Enter new name: ")
        member.set_name(new_name)

    elif choice == "5":
        print("Exiting system. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
