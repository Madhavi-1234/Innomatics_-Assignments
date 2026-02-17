# ----------------------------------------
# Smart Mini Library Management System
# ----------------------------------------

# List to store all books (with some default books)
books = [
    {"title": "Python", "author": "Guido", "borrowed_by": "", "due_date": ""},
    {"title": "DSA", "author": "Madhavi", "borrowed_by": "", "due_date": ""}
]


# Function to add a new book
def add_book(title, author):
    book = {
        "title": title,
        "author": author,
        "borrowed_by": "",
        "due_date": ""
    }
    books.append(book)
    print(f"\nBook '{title}' added successfully!\n")

# Function to borrow a book
def borrow_book(title, borrower, due_date):
    for book in books:
        if book["title"].lower() == title.lower():
            if book["borrowed_by"] == "":
                book["borrowed_by"] = borrower
                book["due_date"] = due_date
                print(f"\nBook '{title}' borrowed by {borrower} until {due_date}.\n")
                return
            else:
                print(f"\nBook '{title}' is already borrowed by {book['borrowed_by']}.\n")
                return
    print(f"\nBook '{title}' not found.\n")

# Function to return a book
def return_book(title):
    for book in books:
        if book["title"].lower() == title.lower():
            if book["borrowed_by"] != "":
                print(f"\nBook '{title}' returned successfully.\n")
                book["borrowed_by"] = ""
                book["due_date"] = ""
                return
            else:
                print(f"\nBook '{title}' was not borrowed.\n")
                return
    print(f"\nBook '{title}' not found.\n")

# Function to view all books
def view_books():
    if not books:
        print("\nLibrary is empty!\n")
        return

    print("\n------ Library Books ------")
    for i, book in enumerate(books, 1):
        status = book["borrowed_by"] if book["borrowed_by"] else "Available"
        due = book["due_date"] if book["due_date"] else "-"
        print(f"{i}. {book['title']} | {book['author']} | {status} | Due: {due}")
    print()

# Main menu
def main_menu():
    while True:
        print("📚 SMART MINI LIBRARY SYSTEM 📚")
        print("1. Add Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. View Books")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        if choice == "1":
            add_book(input("Title: "), input("Author: "))
        elif choice == "2":
            borrow_book(input("Book Title: "), input("Your Name: "), input("Due Date: "))
        elif choice == "3":
            return_book(input("Book Title: "))
        elif choice == "4":
            view_books()
        elif choice == "5":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice!\n")

# Run
main_menu()
