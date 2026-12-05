import mysql.connector
new_db = mysql.connector.connect(host="127.0.0.1",user="root",password="",database="newdata")
new_cursor = new_db.cursor()

new_sql = "DELETE FROM students WHERE name=%s"
name = ("Messi",)
new_cursor.execute(new_sql,name)

new_db.commit()

print(f"{new_cursor.rowcount} record deleted from students table")