import mysql.connector
myDb=mysql.connector.connect(
    host="localhost",
    user="root",
    password=""
    )

mycursor=myDb.cursor()
sql="show Databases"
mycursor.execute(sql)
for x in mycursor:
    print(x)
