import mysql.connector
new_db = mysql.connector.connect(host="127.0.0.1",user="root",password="",database="newdata")
new_cursor = new_db.cursor()

new_sql = "UPDATE students SET code=%s WHERE code=%s"
new_vals = ("CODE07","CODE12")

new_cursor.execute(new_sql,new_vals)

new_db.commit()

print(f"{new_cursor.rowcount} record changed in students table")