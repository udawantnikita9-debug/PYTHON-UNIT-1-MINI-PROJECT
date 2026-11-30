"""Smart Library Management System
Python Programming - Unit 1 menu-driven prototype.
"""

library = []


def add_book():
    """Add a book after validating its ID and copy count."""
    print("\n--- Add a New Book ---")
    book_id = input("Enter Book ID: ").strip()

    if not book_id:
        print("Error: Book ID cannot be empty.")
        return

    for book in library:
        if book["book_id"].casefold() == book_id.casefold():
            print(f"Error: A book with ID '{book_id}' already exists.")
            return

    title = input("Enter Book Title: ").strip()
    author = input("Enter Author Name: ").strip()
    if not title or not author:
        print("Error: Title and author cannot be empty.")
        return

    try:
        total_copies = int(input("Enter Total Number of Copies: ").strip())
        if total_copies <= 0:
            print("Error: Number of copies must be a positive integer.")
            return
    except ValueError:
        print("Error: Please enter a valid whole number for copies.")
        return

    library.append({
        "book_id": book_id,
        "title": title,
        "author": author,
        "total_copies": total_copies,
        "available_copies": total_copies,
    })
    print(f"Book '{title}' added successfully.")


def display_books():
    """Print all books in a formatted table."""
    print("\n--- Library Book List ---")
    if not library:
        print("No books available in the library.")
        return

    print(f"{'ID':<12}{'Title':<28}{'Author':<24}{'Total':<8}{'Available':<10}")
    print("-" * 82)
    for book in library:
        print(
            f"{book['book_id']:<12}{book['title']:<28}{book['author']:<24}"
            f"{book['total_copies']:<8}{book['available_copies']:<10}"
        )


def search_book():
    """Search by exact Book ID or partial title, ignoring letter case."""
    print("\n--- Search a Book ---")
    keyword = input("Enter Book ID or Title to search: ").strip().casefold()
    if not keyword:
        print("Please enter a Book ID or title.")
        return

    results = [
        book for book in library
        if keyword == book["book_id"].casefold()
        or keyword in book["title"].casefold()
    ]
    if not results:
        print("No matching book found.")
        return

    print(f"{'ID':<12}{'Title':<28}{'Author':<24}{'Total':<8}{'Available':<10}")
    print("-" * 82)
    for book in results:
        print(
            f"{book['book_id']:<12}{book['title']:<28}{book['author']:<24}"
            f"{book['total_copies']:<8}{book['available_copies']:<10}"
        )


def issue_book():
    """Issue one copy if the book exists and stock is available."""
    print("\n--- Issue a Book ---")
    book_id = input("Enter Book ID to issue: ").strip()

    for book in library:
        if book["book_id"].casefold() == book_id.casefold():
            if book["available_copies"] > 0:
                book["available_copies"] -= 1
                print(
                    f"Book '{book['title']}' issued successfully. "
                    f"Available copies: {book['available_copies']}."
                )
            else:
                print(f"Sorry, '{book['title']}' is currently out of stock.")
            return

    print("Error: Book ID not found.")


def return_book():
    """Return one copy without exceeding the total copy count."""
    print("\n--- Return a Book ---")
    book_id = input("Enter Book ID to return: ").strip()

    for book in library:
        if book["book_id"].casefold() == book_id.casefold():
            if book["available_copies"] < book["total_copies"]:
                book["available_copies"] += 1
                print(
                    f"Book '{book['title']}' returned successfully. "
                    f"Available copies: {book['available_copies']}."
                )
            else:
                print("Error: All copies of this book are already in the library.")
            return

    print("Error: Book ID not found.")


def display_menu():
    """Show the main menu options."""
    print("\n===== SMART LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add a New Book")
    print("2. Display All Books")
    print("3. Search a Book")
    print("4. Issue a Book")
    print("5. Return a Book")
    print("6. Exit")


def main():
    """Run the menu until the user chooses to exit."""
    actions = {
        "1": add_book,
        "2": display_books,
        "3": search_book,
        "4": issue_book,
        "5": return_book,
    }

    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "6":
            print("Thank you for using the Smart Library Management System. Goodbye!")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
