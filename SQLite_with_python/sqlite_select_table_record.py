import sqlite3

new_connection = sqlite3.connect("data_testing.db")
new_cursor = new_connection.cursor()

new_cursor.execute("SELECT * FROM clients;")
new_data = new_cursor.fetchone()

print(new_data)