
import sqlite3

# Connect to database
connection = sqlite3.connect("database/sap_sales.db")

# Create cursor
cursor = connection.cursor()

# Create customer table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    city TEXT NOT NULL
)
""")

# Create materials table
cursor.execute("""
CREATE TABLE IF NOT EXISTS materials (
    material_id INTEGER PRIMARY KEY AUTOINCREMENT,
    material_name TEXT NOT NULL,
    unit_price REAL NOT NULL
)
""")

# Create sales order table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales_orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    material_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    total_amount REAL NOT NULL,
    order_status TEXT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (material_id) REFERENCES materials(material_id)
)
""")

connection.commit()
connection.close()

print("SAP SD database created successfully!")
