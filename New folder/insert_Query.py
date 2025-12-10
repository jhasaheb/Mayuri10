import mysql.connector

myDb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    db="mayuripython"
    )

mycursor=myDb.cursor()
sql="insert into student(name,address)values('Arvind','virar')"
mycursor.execute(sql)
print("recored inserted")
sql1="select * from student"
mycursor.execute(sql1)
for x in mycursor:
    print(x)
