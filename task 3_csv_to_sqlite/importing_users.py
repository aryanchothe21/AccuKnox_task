import csv
import sqlite3
with open("users.csv",newline="",encoding="utf-8") as f:
    reader=csv.DictReader(f)
    for row in reader:
        print(row)

conn=sqlite3.connect("users.db")
cursor=conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS users(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )''')   


inserted=0
skipped=0
with open("users.csv",newline="",encoding="utf-8") as f:
    reader=csv.DictReader(f)
    for row in reader:
        name=row["name"]
        email=row["email"]
        if "@" not in email:
            print(f"Skipping invalid email: {email}")
            skipped+=1
            continue
        cursor.execute("INSERT OR IGNORE INTO users (name,email) VALUES (?,?)",(name,email))
        if cursor.rowcount==1:
           inserted+=1
        else:
            skipped+=1

conn.commit()


print(f"Inserted:{inserted},Skipped:{skipped}")

cursor.execute("SELECT * FROM  users")
for row in cursor.fetchall():
    print(row)

conn.close()

try:
    with open("users.csv",newline="",encoding="utf-8") as f:
        ...
except FileNotFoundError:
    print("users.csv not found")
            

