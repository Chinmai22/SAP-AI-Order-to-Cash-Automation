
import sqlite3

# Connect to our database
connection = sqlite3.connect("database/sap_sales.db")

# Create cursor
cursor = connection.cursor()

# Insert customer information
customers = [
    ("ABC Technologies", "Chennai"),
    ("XYZ Solutions", "Bengaluru"),
    ("Global Electronics", "Coimbatore")
]

cursor.executemany("""
INSERT INTO customers (customer_name, city)
VALUES (?, ?)
""", customers)

# Insert material information
materials = [
    ("Laptop", 50000),
    ("Monitor", 15000),
    ("Keyboard", 2000)
]

cursor.executemany("""
INSERT INTO materials (material_name, unit_price)
VALUES (?, ?)
""", materials)

# Save changes
connection.commit()

print("Customer and material data inserted successfully!")

# Close connection
connection.close()
