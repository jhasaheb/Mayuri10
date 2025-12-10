import mysql.connector

myDb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    db="mayuripython"
    )

mycursor=myDb.cursor()
sql="select * from student"
mycursor.execute(sql)
for x in mycursor:
    print(x)
