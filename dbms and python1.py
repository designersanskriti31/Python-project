import mysql.connector
mydb=mysql.connector.connect(host="localhost", user="root",password="123456789")
cur=mydb.cursor()
cur.execute('show databases')

