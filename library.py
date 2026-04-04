import re
import json
class Library:
    def __init__(self):
        self.books = {}
        self.students = {}
 def add_book(self, book_id, title, author):
        self.books[book_id] = {
            "title": title,
            "author": author,
            "available": True
        }
        print("Book added successfully!")
def display_books(self):
        for book_id, details in self.books.items():
            print(f"{book_id} | {details['title']} | {details['author']} | Available: {details['available']}")
def add_student(self, student_id, name):
        if re.match(r"S\d{3}", student_id):
            self.students[student_id] = {"name": name}
            print("Student added successfully!")
        else:
            print("Invalid Student ID format! Use S001 format.")
def issue_book(self, book_id, student_id):
        if book_id in self.books:
            if self.books[book_id]["available"]:
                self.books[book_id]["available"] = False
                print(f"Book issued to {student_id}")
            else:
                print("Book not available!")
        else:
            print("Book not found!")
def return_book(self, book_id):
        if book_id in self.books:
            self.books[book_id]["available"] = True
            print("Book returned successfully!")
        else:
            print("Invalid Book ID!")
def save_data(self):
        with open("library_data.json", "w") as file:
            json.dump(self.books, file)
        print("Data saved!")
def load_data(self):
        try:
            with open("library_data.json", "r") as file:
                self.books = json.load(file)
            print("Data loaded!")
        except:
            print("No previous data found.")
def main():
    lib = Library()
    lib.load_data()

    while True:
        print("\n1.Add Book\n2.Display Books\n3.Add Student\n4.Issue Book\n5.Return Book\n6.Save\n7.Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            book_id = input("Enter Book ID: ")
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            lib.add_book(book_id, title, author)

        elif choice == "2":
            lib.display_books()

        elif choice == "3":
            sid = input("Enter Student ID: ")
            name = input("Enter Name: ")
            lib.add_student(sid, name)

        elif choice == "4":
            book_id = input("Enter Book ID: ")
            student_id = input("Enter Student ID: ")
            lib.issue_book(book_id, student_id)

        elif choice == "5":
            book_id = input("Enter Book ID: ")
            lib.return_book(book_id)

        elif choice == "6":
            lib.save_data()

        elif choice == "7":
            break

        else:
            print("Invalid choice!")

main()
