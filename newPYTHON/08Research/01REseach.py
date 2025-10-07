# Now your system can:

# Add books safely (no duplicates)

# Remove/search/display books

# Borrow and return (updates copies)

# Save everything into library.json automatically




import json
import os

# Book class
class Book:
    def __init__(self, title, author, year, copies):
        self.title = title
        self.author = author
        self.year = year
        self.copies = copies

    def display_info(self):
        print(f"Title : {self.title}")
        print(f"Author: {self.author}")
        print(f"Year  : {self.year}")
        print(f"Copies: {self.copies}")
        print("-" * 30)

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "copies": self.copies
        }

# Library class
class Library:
    def __init__(self, filename="library.json"):
        self.books = []
        self.filename = filename
        self.load_books()

    def add_book(self, book):
        # Prevent duplicate titles
        for b in self.books:
            if b.title.lower() == book.title.lower():
                print(f"⚠️ Book '{book.title}' already exists!\n")
                return
        self.books.append(book)
        self.save_books()
        print(f"✅ Book '{book.title}' added!\n")

    def remove_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                self.books.remove(book)
                self.save_books()
                print(f"🗑️ Book '{title}' removed!\n")
                return
        print(f"❌ Book '{title}' not found!\n")

    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                print("📖 Book found:")
                book.display_info()
                return
        print(f"❌ Book '{title}' not found!\n")

    def display_all_books(self):
        if not self.books:
            print("📂 No books in the library yet!\n")
        else:
            print("📚 All Books in Library:")
            for book in self.books:
                book.display_info()

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.copies > 0:
                    book.copies -= 1
                    self.save_books()
                    print(f"📕 You borrowed '{title}'. Copies left: {book.copies}\n")
                else:
                    print(f"⚠️ No copies of '{title}' available!\n")
                return
        print(f"❌ Book '{title}' not found!\n")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                book.copies += 1
                self.save_books()
                print(f"📗 You returned '{title}'. Copies now: {book.copies}\n")
                return
        print(f"❌ Book '{title}' not found!\n")

    def save_books(self):
        data = [book.to_dict() for book in self.books]
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def load_books(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                for item in data:
                    book = Book(item['title'], item['author'], item['year'], item['copies'])
                    self.books.append(book)

# Main program
def main():
    library = Library()

    while True:
        print("----- Library Menu -----")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Search Book")
        print("4. Display All Books")
        print("5. Exit")
        print("6. Borrow Book")
        print("7. Return Book")

        try:
            choice = int(input("Enter your choice (1-7): "))
        except ValueError:
            print("⚠️ Invalid input! Enter a number.\n")
            continue

        if choice == 1:
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            year = input("Enter publication year: ")
            try:
                copies = int(input("Enter number of copies: "))
            except ValueError:
                print("⚠️ Invalid number of copies! Book not added.\n")
                continue
            book = Book(title, author, year, copies)
            library.add_book(book)

        elif choice == 2:
            title = input("Enter book title to remove: ")
            library.remove_book(title)

        elif choice == 3:
            title = input("Enter book title to search: ")
            library.search_book(title)

        elif choice == 4:
            library.display_all_books()

        elif choice == 5:
            print("👋 Exiting program. Goodbye!")
            break

        elif choice == 6:
            title = input("Enter book title to borrow: ")
            library.borrow_book(title)

        elif choice == 7:
            title = input("Enter book title to return: ")
            library.return_book(title)

        else:
            print("⚠️ Invalid choice! Enter a number between 1-7.\n")

if __name__ == "__main__":
    main()
