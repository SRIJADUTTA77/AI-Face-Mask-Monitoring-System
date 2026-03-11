import sqlite3

conn = sqlite3.connect("violations.db")
cursor = conn.cursor()

cursor.execute("DELETE FROM violations")
cursor.execute("DELETE FROM sqlite_sequence WHERE name='violations'")

conn.commit()
conn.close()

print("Database cleaned successfully.")