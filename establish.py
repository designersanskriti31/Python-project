import mysql.connector
#from mysql.connector.plugins import caching_sha2_password
mydb=mysql.connector.connect(host="localhost", user="root",password="123456789")
if mydb.is_connected():
    print("Established")
