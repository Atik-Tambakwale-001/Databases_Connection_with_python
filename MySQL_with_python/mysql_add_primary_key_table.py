import mysql.connector
new_db = mysql.connector.connect(host="127.0.0.1",user="root",password="",database="newdata")
new_cursor = new_db.cursor()

# Add Primary Key when creating Table Query
new_cursor.execute("CREATE TABLE client (id INT AUTO_INCREMENT PRIMARY KEY,name VARCHAR(255),code VARCHAR(255))")
