import mysql.connector
myDb=mysql.connector.connect(
    host="localhost",
    user="root",
    password=""
    )

mycursor=myDb.cursor()
sql="create Database MayuriPython"
mycursor.execute(sql)
print("Database Created")
