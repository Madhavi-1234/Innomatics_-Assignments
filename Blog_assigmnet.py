import json

# ---------------------------
# Mini Library Tracker v2
# ---------------------------

FILENAME = "books_data.json"

# Load books from file if exists
try:
    with open(FILENAME, "r") as f:
        books = json.load(f)
except:
    books = [
        {"title": "Python Basics", "author": "John Smith", "borrowed_by": "", "due_date": ""},
        {"title": "Data Structures", "author": "R. Sharma", "borrowed_by": "", "due_date": ""}
    ]

def save_books():
    with open(FILENAME, "w") as f:
        json.dump(books, f, indent=4)

# Add book
def add_book(title, author):
    books.append({"title": title, "author": author, "borrowed_by": "", "due_date": ""})
    save_books()
    print(f"\n✅ Book '{title}' added!\n")

# Borrow book
def borrow_book(title, borrower, due_date):
    for book in books:
        if book["title"].lower() == title.lower():
            if not book["borrowed_by"]:
                book["borrowed_by"] = borrower
                book["due_date"] = due_date
                save_books()
                print(f"\n📖 '{title}' borrowed by {borrower} until {due_date}\n")
                return
            else:
                print(f"\n⚠ Already borrowed by {book['borrowed_by']}\n")
                return
    print("\n❌ Book not found\n")

# Return book
def return_book(title):
    for book in books:
        if book["title"].lower() == title.lower():
            if book["borrowed_by"]:
                book["borrowed_by"] = ""
                book["due_date"] = ""
                save_books()
                print(f"\n📗 '{title}' returned successfully!\n")
                return
            else:
                print("\n⚠ Book was not borrowed\n")
                return
    print("\n❌ Book not found\n")

# Delete book
def delete_book(title):
    for book in books:
        if book["title"].lower() == title.lower():
            books.remove(book)
            save_books()
            print(f"\n🗑 '{title}' deleted from library\n")
            return
    print("\n❌ Book not found\n")

# View books
def view_books(filter_available=False):
    if not books:
        print("\nLibrary empty!\n")
        return
    print("\n------ Library Books ------")
    for i, book in enumerate(books, 1):
        status = book["borrowed_by"] if book["borrowed_by"] else "Available"
        due = book["due_date"] if book["due_date"] else "-"
        if filter_available and status != "Available":
            continue
        print(f"{i}. {book['title']} | {book['author']} | {status} | Due: {due}")
    print()

# Search book
def search_books(query):
    results = [b for b in books if query.lower() in b["title"].lower() or query.lower() in b["author"].lower()]
    if results:
        print("\n📌 Search Results:")
        for i, book in enumerate(results, 1):
            status = book["borrowed_by"] if book["borrowed_by"] else "Available"
            due = book["due_date"] if book["due_date"] else "-"
            print(f"{i}. {book['title']} | {book['author']} | {status} | Due: {due}")
        print()
    else:
        print("\n❌ No books found\n")

# Main menu
def main_menu():
    while True:
        print("\n📚 MINI LIBRARY TRACKER v2 📚")
        print("1. Add Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. Delete Book")
        print("5. View All Books")
        print("6. View Available Books Only")
        print("7. Search Book")
        print("8. Exit")

        choice = input("Enter choice (1-8): ").strip()
        if choice == "1":
            add_book(input("Title: ").strip(), input("Author: ").strip())
        elif choice == "2":
            borrow_book(input("Title to borrow: ").strip(), input("Your name: ").strip(), input("Due Date (DD-MM-YYYY): ").strip())
        elif choice == "3":
            return_book(input("Title to return: ").strip())
        elif choice == "4":
            delete_book(input("Title to delete: ").strip())
        elif choice == "5":
            view_books()
        elif choice == "6":
            view_books(filter_available=True)
        elif choice == "7":
            search_books(input("Enter title/author to search: ").strip())
        elif choice == "8":
            print("\n👋 Exiting Library Tracker. Goodbye!")
            break
        else:
            print("\n❌ Invalid choice!\n")

# Run menu
main_menu()




