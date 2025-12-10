import mysql.connector

myDb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    db="mayuripython"
    )

mycursor=myDb.cursor()
sql="Create table student(id int primary key Auto_Increment,name char(100),address char(100))"
mycursor.execute(sql)
print("Table Created")
