import mysql.connector as MyConn

#Step no 1 create connection with SQL in python

mydb=MyConn.connect(host="localhost",username="root",password="jutt@144")

# print(mydb,"connection Established....")

#Step no 2 create database using python in sql

# db_curser=mydb.cursor()

# db_curser.execute("create database LearnCoding")


# print("Database created !!!")

#Step no 3 create table using python in sql

db_curser=mydb.cursor()

db_curser.execute("create table Emp(id int,name varchar(20) )")

print("table created !!!")