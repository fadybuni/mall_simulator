import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="fadymacc",
    database="mall"
)

cursor = db.cursor()
print("Connected successfully! Tables in mall DB:")
cursor.execute("SHOW TABLES")
for table in cursor.fetchall():
    print(table)
