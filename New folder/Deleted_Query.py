import mysql.connector

myDb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    db="mayuripython"
    )

mycursor=myDb.cursor()
sql="delete from student where id=2"
mycursor.execute(sql)
print("recored deleted")
sql1="select * from student"
mycursor.execute(sql1)
for x in mycursor:
    print(x)
