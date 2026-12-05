import mysql.connector
new_db = mysql.connector.connect(host="127.0.0.1",user="root",password="",database="newdata")

new_cursor = new_db.cursor()
new_cursor.execute("ALTER TABLE students ADD COLUMN id INT AUTO_INCREMENT PRIMARY KEY")