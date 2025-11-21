import mysql.connector

# MySQL Connection
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="jutt@144",
    database="library_app"
)

def add_book():
    bn = input("Enter Book Name: ")
    ba = input("Enter Author's Name: ")
    c = int(input("Enter Book Code: "))
    t = int(input("Total Books: "))
    s = input("Enter Subject: ")
    data = (bn, ba, c, t, s)
    sql = 'INSERT INTO books VALUES(%s, %s, %s, %s, %s)'
    c = con.cursor()
    c.execute(sql, data)
    con.commit()
    print("Book Added Successfully")

def display_books():
    sql = "SELECT * FROM books"
    c = con.cursor()
    c.execute(sql)
    results = c.fetchall()
    for row in results:
        print(f"Book Name: {row[0]}, Author: {row[1]}, Code: {row[2]}, Total: {row[3]}, Subject: {row[4]}")

# Main Menu
while True:
    print("\nLibrary Management System")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Exit")
    choice = input("Enter your choice: ")
    if choice == '1':
        add_book()
    elif choice == '2':
        display_books()
    elif choice == '3':
        break