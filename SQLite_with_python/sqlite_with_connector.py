import sqlite3

with sqlite3.connect("data_tesing.db") as new_connection:
    new_cursor = new_connection.cursor()
    new_sql = "SELECT datetime('now','localtime')"
    new_dtime = new_cursor.execute(new_sql).fetchone()[0]
    print(new_dtime)