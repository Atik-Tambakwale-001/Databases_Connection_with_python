import mysql.connector
new_db = mysql.connector.connect(host="127.0.0.1",user="root",password="")

new_cursor=new_db.cursor()
new_cursor.execute("SHOW DATABASES")
for n in new_cursor:
    print(n)