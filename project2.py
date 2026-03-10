import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(host = 'localhost',
                                         database = 'project2',
                                         user = 'root',
                                         password = 'Citizen@1136')
    
    if connection.is_connected():
        db_Info = connection.get_server_info()
        print("Connected to MySQL Server version ", db_Info)
        cursor = connection.cursor()
        cursor.execute("select database();")
        record = cursor.fetchone()
        print("You're connected to database: ", record)

    with connection.cursor() as cursor:
        
        # 1. In table “Titles”, there is already some data: the ID for each title, 
        # their names, etc. Your program should print out all the data in this table. 
        print()
        sql = "SELECT * FROM publishers"
        cursor.execute(sql)
        result = cursor.fetchall()
        print("Function 1: ")
        print("Query Results: ")
        for row in result:
            print(row[0], row[1], row[2], row[3])
        print()
 
        # 2. Create a table customer (custID, custName, zip, city, state).
        sql = "CREATE TABLE IF NOT EXISTS customer (custID INT PRIMARY KEY, custName VARCHAR(30), zip VARCHAR(30), city VARCHAR(30), state VARCHAR(10))"
        cursor.execute(sql)
        print("Function 2: ")
        print("Customer table created successfully!")
        print()

        # 3. Insert 5 customers (‘ABRAHAM SILBERSCHATZ’, ' HENRY KORTH ',
        # 'CALVIN HARRIS', 'MARTIN GARRIX' and ' JAMES GOODWILL'.) into table
        # “customer” with the custID, custName, zip, city and state
        customers = [
            (1, 'ABRAHAM SILBERSCHATZ', '00000', 'San Bernardino', 'CA'),
            (2, 'HENRY KORTH', '00001', 'Riverside', 'CA'),
            (3, 'CALVIN HARRIS', '00002', 'Moreno Valley', 'CA'),
            (4, 'MARTIN GARRIX', '00003', 'Redlands', 'CA'),
            (5, 'JAMES GOODWILL', '00004', 'Yucaipa', 'CA')
        ]
        for customer in customers:
            sql = f"INSERT IGNORE INTO customer VALUES ({customer[0]}, '{customer[1]}', '{customer[2]}', '{customer[3]}', '{customer[4]}')"
            cursor.execute(sql)

        print("Function 3: ")
        print("Customers inserted created successfully!")
        print("Table results: ")
        sql = "SELECT * FROM customer"
        cursor.execute(sql)
        result = cursor.fetchall()
        for row in result:
            print(row[0], row[1], row[2], row[3], row[4])
        print()

        # 4. Find the publisher who has published the most titles. If 2 or more publishers are
        # tied for the most number of titles, then your program should print all of them.
        cursor = connection.cursor()
        sql = """SELECT p.pname, COUNT(t.titleID) AS totalTitle 
                 FROM publishers p JOIN titles t ON p.pubID = t.pubID 
                 GROUP BY p.pname 
                 HAVING COUNT(t.titleID) = (SELECT MAX(totalTitle) 
                 FROM (SELECT COUNT(t.titleID) AS totalTitle 
                 FROM publishers p JOIN titles t ON p.pubID = t.pubID 
                 GROUP BY p.pname) AS subquery)"""
        cursor.execute(sql)
        result = cursor.fetchall()

        print("Function 4: ")
        print("Publisher(s) who has(have) published the most: ")
        for row in result:
            print(f"{row[0]}, - {row[1]} titles")
        print()

        # 5. List all the authors and the total price of their published titles, in order of greatest
        # to least total price. If an author has no published titles, they do not need to be listed.
        sql = """SELECT a.aName, SUM(t.price) AS totalPrice
                 FROM authors a
                 JOIN titleauthors ta ON a.auID = ta.auID
                 JOIN titles t ON ta.titleID = t.titleID
                 GROUP BY a.aName
                 HAVING totalPrice > 0
                 ORDER BY totalPrice DESC"""
        cursor.execute(sql)
        result = cursor.fetchall()
        
        print("Function 5: ")
        print("Authors and total price of their titles:")
        for row in result:
            print(f"{row[0]} - price: ${row[1]}")
        print()

        # 6. Find the names of all titles which have more than 1 author who wrote it.
        sql = """SELECT t.title
                FROM titles t
                JOIN titleauthors ta ON t.titleID = ta.titleID
                GROUP BY t.titleID, t.title
                HAVING COUNT(ta.auID) > 1"""
        cursor.execute(sql)
        result = cursor.fetchall()

        print("Function 6: ")
        print("Titles with more than one author:")
        for row in result:
            print(row[0])
        print()
        
        # 7. Find the names of all publishers who have published a book with a price below
        # $500, with a cover type of “Paper Back”.
        sql = """SELECT DISTINCT p.pname
                 FROM publishers p
                 JOIN titles t ON p.pubID = t.pubID
                 WHERE t.cover = 'Paper Back' AND t.price < 500"""
        cursor.execute(sql)
        result = cursor.fetchall()

        print("Function 7: ")
        print("Publisher(s) with paperback books under $500: ")
        for row in result:
            print(row[0])
        print()

        # 8. Write a query to retrieve the names of all authors who have written books whose
        # subjects contain the word “JAVA”, but have not written any books on the subject
        # “VISUAL BASIC.NET”.
        sql = """SELECT DISTINCT a.aName
                 FROM authors a
                 JOIN titleauthors ta ON a.auID = ta.auID
                 JOIN titles t ON ta.titleID = t.titleID
                 JOIN subjects s ON t.subID = s.subID
                 WHERE INSTR(s.sName, 'JAVA') > 0 AND a.auID NOT IN (
                    SELECT a.auID
                    FROM authors a
                    JOIN titleauthors ta ON a.auID = ta.auID
                    JOIN titles t ON ta.titleID = t.titleID
                    JOIN subjects s ON t.subID = s.subID
                    WHERE s.sName = 'VISUAL BASIC.NET')"""
        cursor.execute(sql)
        result = cursor.fetchall()

        print("Function 8: ")
        print("Authors who wrote Java but not VB:")
        for row in result:
            print(row[0])
        print()

        # 9. Write a query to retrieve the names of all publishers whose email addresses
        # contains the domain “.com”.
        sql = """SELECT pname, email
                 FROM publishers
                 WHERE email LIKE '%@%.com'""" # % acts as a wildcard so check 
        cursor.execute(sql)
        result = cursor.fetchall()

        print("Function 9: ")
        print("Publishers and emails that contain '.com':")
        for row in result:
            print(f"{row[0]} - email: {row[1]}")
        print()

        # 10. Form a query to decrease the price of all books published before 2003 by 5%
        # and increase the price of all books published after 2004 by 15%.
        sql = """UPDATE titles
                 SET price = CASE
                 WHEN pubDate < '2003-01-01' THEN price - (price * 0.05)
                 WHEN pubDate > '2004-12-31' THEN price + (price * 0.15)
                 ELSE price END"""
        cursor.execute(sql)
        connection.commit()

        print("Function 10: ")
        select_sql = """
        SELECT price
        FROM titles
        """
        cursor.execute(select_sql)
        result = cursor.fetchall()

        print("Updated Prices:")
        for row in result:
            print(f"${row[0]}")
        print()

except Error as e:
    print("Error while connecting to MySQL", e)
finally:
    if (connection.is_connected()):
        cursor.close()
        connection.close()
        print("MySQL connection is closed")
print()

