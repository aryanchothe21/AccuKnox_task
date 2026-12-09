import requests
import sqlite3

url="https://openlibrary.org/search.json?q=python&limit=20"
response=requests.get(url)
data=response.json()
books=data["docs"]
print(books)

clean_books=[]

for book in books:
    title=book.get("title")
    author=book.get("author_name",["Unknown"])[0]
    year=book.get("first_publish_year")
    clean_books.append((title,author,year))

print(clean_books)


conn=sqlite3.connect("books.db")
cursor=conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS books(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                author TEXT,
                year INTEGER,
                UNIQUE(title, author))''')

for item in clean_books:
    cursor.execute("INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)", item)

conn.commit()

cursor.execute("SELECT * FROM books")
rows=cursor.fetchall()

for row in rows:
    print(row)

conn.close()
