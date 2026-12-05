import mysql.connector
new_db = mysql.connector.connect(host="127.0.0.1",user="root",password="",database="newdata")
new_cursor = new_db.cursor()
new_cursor.execute("CREATE TABLE students (name VARCHAR(255),code VARCHAR(255))")

new_cursor.execute("SHOW TABLES")
for table in new_cursor:
    print(table)