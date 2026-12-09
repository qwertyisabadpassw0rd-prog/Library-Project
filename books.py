from itertools import count

def next_id(prefix: str, existing_ids) ->str:
    """Generate the next free id"""
    for number in count(1):
        candidate = f"{prefix}{number}"
        if candidate not in existing_ids:
            return candidate


def search_books(books: dict, query: str, field: str) -> list[dict]:
    if field not in("title", "author", "genre"): 
        raise ValueError("Search field must be title/author/genre")

    query = query.strip().lower()
    if not query:
        raise ValueError("Search test cannot be empty")

    return [book for book in books.values() if query in book[field].lower()]


def add_book(books: dict, title: str, author: str, genre: str, copies: int = 1) ->dict:

    title, author, genre = title.strip(), author.strip(), genre.strip()

    if not title or not author or not genre:
        raise ValueError("Title, author and genre cannot be empty")
    if copies < 1:
        raise ValueError("Copies must at least be 1")

    book_id = next_id("B", books.keys())
    books[book_id] = {
        "id": book_id, 
        "title": title,
        "author": author,
        "genre": genre,
        "copies": copies
    }

    return books[book_id]