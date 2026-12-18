import sqlite3

connection = sqlite3.connect('shop.db')

cursor = connection.cursor()

#print(dir(cursor))

cursor.execute("""CREATE TABLE IF NOT EXISTS customers 
    (ID integer PRIMARY KEY,
    Name TEXT NOT NULL,
    City TEXT )""")
#cursor.execute("""INSERT INTO customers (Name, City) VALUES('Anna', 'Warszawa')""")
#cursor.execute("""INSERT INTO customers (Name, City) VALUES('Marek', 'Kraków')""")
#cursor.execute("""INSERT INTO customers (Name) VALUES('Ewa')""")
connection.commit()

cursor.execute("SELECT * FROM customers")
rows = cursor.fetchall()
print(rows)

assert len(rows) == 3, f"Expected 3,got {len(rows)}"
assert (rows[2][2]) is None, f"Expected None,got {rows[2][2]}"

#cursor.execute(""" DROP TABLE IF EXISTS orders """)
cursor.execute("""CREATE TABLE IF NOT EXISTS orders
    (ID integer PRIMARY KEY,
    Customer_ID integer NOT NULL,
    Item text NOT NULL,
    Price integer NOT NULL)""")
#cursor.execute("""INSERT INTO orders (Customer_ID, Item, Price ) VALUES (1, 'Coat', 1500 )""")
#cursor.execute("""INSERT INTO orders (Customer_ID, Item, Price ) VALUES (1, 'Hat', 300 )""")
#cursor.execute("""INSERT INTO orders (Customer_ID, Item, Price ) VALUES (2, 'Gloves', 500 )""")
#cursor.execute("""INSERT INTO orders (Customer_ID, Item, Price ) VALUES (3, 'Blouse', 600 )""")
connection.commit()

cursor.execute("""SELECT COUNT(*) FROM orders
JOIN  customers
ON customers.ID = orders.Customer_ID
WHERE Name = 'Anna' """)

rows_2 = cursor.fetchall()
print(rows_2)
assert (rows_2[0][0]) == 2, f"Expected 2, got {rows_2[0][0]}"

cursor.execute("""SELECT ID FROM customers
WHERE name = 'Marek' """)

id_marek = cursor.fetchall()
print(id_marek)

cursor.execute("""DELETE FROM orders WHERE Customer_ID = 2 """)
connection.commit()

cursor.execute("""SELECT COUNT(*) FROM orders""")
orders_count = cursor.fetchall()
assert (orders_count[0][0]) == 3, f"Expected 3, got {orders_count[0][0]}"









