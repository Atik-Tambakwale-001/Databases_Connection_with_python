import sqlite3

new_connection = sqlite3.connect("data_testing.db")
new_cursor = new_connection.cursor()

new_cursor.execute("CREATE TABLE clients (Name TEXT,Number INT);")
new_cursor.execute("INSERT INTO clients VALUES('Dany',2030);")

new_connection.commit()
new_connection.close()