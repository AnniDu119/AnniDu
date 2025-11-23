# import sqlite3
# print('hello')

# conn = sqlite3.connect('school.db')
# cursor = conn.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS test (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     name TEXT NOT NULL,
#     grade INTEGER NOT NULL
# )
# """)


# # Insert a student

# cursor.execute("INSERT INTO test (name, grade) VALUES (?, ?)", ("Fernando", 98))

# conn.commit()




# cursor.execute("SELECT * FROM test")
# rows = cursor.fetchall()

# for row in rows:
#     print(row)

# conn.close()


# import os
# print(os.path.abspath("school.db"))


import sqlite3

conn = sqlite3.connect('school.db')
cursor = conn.cursor()

# Query to list all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

for table in tables:
    print(table[0])

cursor.execute("SELECT * FROM sqlite_sequence")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()


