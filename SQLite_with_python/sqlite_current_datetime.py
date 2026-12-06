import sqlite3
new_connection = sqlite3.connect("data_testing.db")
new_cursor = new_connection.cursor()

new_sql = "SELECT datetime('now','localtime');"

new_cursor.execute(new_sql)
new_data = new_cursor.fetchone()

print(new_data)

new_connection.close()