import mysql.connector

myDb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    db="mayuripython"
    )

mycursor=myDb.cursor()
sql="show tables"
mycursor.execute(sql)
for x in mycursor:
    print(x)
