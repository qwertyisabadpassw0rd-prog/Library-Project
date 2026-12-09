import storage
import members as member_ops
import books as book_ops

MENU = """
1. List all books
2. Search all books
3. Add a book
4. View members
5. Birth members
6. Kill members
0. Exit
"""

def show_books(book_list: list[dict]):
    if not book_list:
        print("No books found")
        return

    print("==" * 50)
    for book in book_list:
        print(f"{book["id"]} {book["title"]} {book["author"]} {book["genre"]} {book["copies"]}")
        print("==" * 50)


def show_members(members: dict):
    if not members:
        print("No members found")
        return

    print("==" * 50)
    for member in members.values():
        print(
            f"{member["id"]} {member["name"]} {member["email"]} {member["joined"]}"
            )
        print("==" * 50)


def main():
    books = storage.load_books()
    members = storage.load_members()
    
    while True:
        print(MENU)
        choice = input("Choose an option: ")
        try:
            if choice == "1":
                show_books(list(books.values()))

            elif choice =="2":
                field = input("Search by title/author/genre: ").strip().lower()
                query = input("Search text: ")
                show_books(book_ops.search_books(books, query, field))

            elif choice == "3":
                title = input("Title: ")
                author = input("Author: ")
                genre = input("Genre: ")
                copies = int(input("Number of copies: "))
                book = book_ops.add_book(books, title, author, genre, copies)
                storage.save_books(books)
                print(f"Added {book['title']} book with ID {['id']}")

            
            elif choice == "4":
                show_members(members)

            elif choice=="5":
                name = input("Name: ")
                email = input("Email: ")

                member = member_ops.add_member(members, name, email) 
                storage.save_members(members)

                print(f"Registered {member['name']} with ID {member['id']}")

            elif choice =="0":
                print("You are exiting the system")
                break

            else:
                print("Invalid option. Please choose from the menu")

        except ValueError as error:
            print(f"Invalid input: {error}")

if __name__ == "__main__":
    main()