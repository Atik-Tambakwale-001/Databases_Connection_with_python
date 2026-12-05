import mysql.connector
new_db = mysql.connector.connect(host="127.0.0.1",user="root",password="",database="newdata")
new_cursor = new_db.cursor()

new_cursor.execute("SELECT * FROM students WHERE name='Ronaldo'")

new_data = new_cursor.fetchall()

for data in new_data:
    print(data)