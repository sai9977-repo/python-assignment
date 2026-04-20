import sqlite3

DB_PATH = "db/movies.db"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print("Tables:", tables)

cursor.execute("PRAGMA table_info(movies);")
columns = cursor.fetchall()
print("\nMovies table columns:")
for col in columns:
    print(col)

cursor.execute("SELECT * FROM movies LIMIT 5;")
rows = cursor.fetchall()
print("\nSample rows:")
for row in rows:
    print(row)

conn.close()