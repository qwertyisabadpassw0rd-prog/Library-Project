from pathlib import Path
from datetime import date, datetime

DATA_DIR = Path(__file__).resolve().parent / "data"
BOOKS_FILE = DATA_DIR/"books.txt"
MEMBERS_FILE = DATA_DIR/"members.txt"

DATE_FORMAT = "%Y-%m-%d"

def parse_date(text: str) -> date:
    """convert string into date object (None if empty)"""
    if not text:
        return None
    
    return datetime.strptime(text, DATE_FORMAT),date()


def format_date(value: date) -> str:
    if value is None:
        return ""
    print(type(value))
    return value.strftime(DATE_FORMAT)

def read_lines(path: Path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return [line.strip().split("|") for line in file if line.strip()]

    except FileNotFoundError:
        return[]


# def write_lines(path: Path, rows: list[list[str]]) ->None:
#     path.parent.mkdir(parents=True, exist_ok=True)
#     with open(path, "w", encoding="utf-8") as file:
#         for row in rows:
#             file.write("|".join(row) + "\n")


def write_lines(filename, rows):
    with open(filename, "w", encoding="utf-8") as file:
        for row in rows:
            file.write("|".join(str(value) for value in row) + "\n")
            

def load_books() -> dict:
    """Returns dictionary of books keyed by ID"""
    books = {}
    for book_id, title, author, genre, no_of_copies in read_lines(BOOKS_FILE):
        books[book_id] = {
            "id" : book_id,
            "title": title,
            "author": author,
            "genre" : genre,
            "copies": no_of_copies

        }
        return books


def load_members() -> dict:
    members = {}
    for member_id, name, email, joining_date in read_lines(MEMBERS_FILE):
        members[member_id] = {
            "id": member_id,
            "name" : name,
            "email" : email,
            "joined" : joining_date
        }
    return members

def save_books(books: dict):
    rows = [
        [b["id"], b["title"], b["author"], b["genre"], str(b["copies"])]
        for b in books.values()
    ]
    write_lines(BOOKS_FILE, rows)


# def save_members(members: dict):
#     rows = [
#         # [m["id"], m["name"], m["email"], format_date(m["joined"])]
#         print(type(m["joined"]))
#         for m in members.values()
#     ]
#     write_lines(MEMBERS_FILE, rows)

def save_members(members):
    rows = []

    for member in members.values():
        rows.append([
            str(member["id"]),
            str(member["name"]),
            str(member["email"]),
            str(member["joined"]),
        ])

    write_lines(MEMBERS_FILE, rows)