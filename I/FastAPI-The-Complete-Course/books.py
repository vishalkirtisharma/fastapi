"""
This is a simple web application that helps you manage a list of books.
It allows you to see all books, find books by title or author, add new books,
update existing books, and delete books. You can think of it as a digital
library where you can look up and organize your books easily.

The application uses FastAPI, a tool that helps create web services quickly.
"""

from fastapi import FastAPI,Body

app = FastAPI()

BOOKS = [
    {
        "title": "Atomic Habits",
        "author": "James Clear",
        "category": "Self-help"
    },
    {
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "category": "Fiction"
    },
    {
        "title": "Deep Work",
        "author": "Cal Newport",
        "category": "Productivity"
    },
    {
        "title": "Sapiens: A Brief History of Humankind",
        "author": "Yuval Noah Harari",
        "category": "History"
    },
    {
        "title": "The Lean Startup",
        "author": "Eric Ries",
        "category": "Business"
    }
]

@app.get('/f')
# A simple test endpoint that returns a friendly "Hello World" message.
async def first_api():
    return {'Message':'Hello World'}

@app.get('/books')
# Returns the full list of books available in the collection.
async def read_all_books():
    return BOOKS

@app.get('/books/title/{book_title}')
# Searches for a book by its title (case-insensitive).
# Returns the book details if found, otherwise a "Book not found" message.
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book
    return {"message": "Book not found"}

@app.get('/books/author/{books_author}')
# Finds books by a specific author and category (both case-insensitive).
# Returns a list of matching books.
async def read_category_by_query(books_author:str, category:str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == books_author.casefold() and \
           book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return



@app.post('/books/create_book')
# Adds a new book to the collection.
# The book details should be provided in the request body.
async def create_book(new_book = Body()):
    BOOKS.append(new_book)

@app.put('/books/update_books')
# Updates an existing book's details based on the title.
# The updated book details should be provided in the request body.
# Returns the updated list of books.
async def update_books(update_books = Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == update_books.get('title').casefold():
            BOOKS[i] = update_books

    return BOOKS


@app.delete('/book/delete_books/{book_title}')
# Deletes a book from the collection by its title (case-insensitive).
# Returns the updated list of books.
async def delete_book(book_title:str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
            break
        
    return BOOKS


# @app.get('/books/buyauthor/{author}')
# async def read_books_by_author_path(author:str):
#     books_to_return = []
#     for book in BOOKS:
#         if book.get('author').casefold() == author.casefold():
#             books_to_return.append(book)
        
#     return books_to_return

@app.get('/books/buyauthor')
async def read_books_by_author_path(author=Body()):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == author.casefold():
            books_to_return.append(book)
        
    return books_to_return
