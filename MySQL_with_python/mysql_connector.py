import mysql.connector
new_db = mysql.connector.connect(host="127.0.0.1",user="root",password="")
print(new_db)