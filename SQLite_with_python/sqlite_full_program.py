import sqlite3
new_values = [
    ("Rolando",7),
    ("Messi",30),
    ("Salah",11),
]
with sqlite3.connect("data_testing.db") as new_connection:
    new_cursor = new_connection.cursor()
    new_cursor.execute("DROP TABLE IF EXISTS clients")
    new_cursor.execute("CREATE TABLE clients (Name TEXT,Number INT);")
    new_cursor.executemany("INSERT INTO clients VALUES(?,?)",new_values)
    new_cursor.execute("SELECT Name,Number FROM clients WHERE Number > 7;")

    for x in new_cursor.fetchall():
        print(x)