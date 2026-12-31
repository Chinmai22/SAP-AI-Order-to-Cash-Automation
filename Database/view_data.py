
import sqlite3

# Connect to our database
connection = sqlite3.connect("database/sap_sales.db")

# Create cursor
cursor = connection.cursor()

# Display customer information
print("\nCUSTOMER DETAILS")

cursor.execute("SELECT * FROM customers")

customers = cursor.fetchall()

for customer in customers:
    print(customer)


# Display material information
print("\nMATERIAL DETAILS")

cursor.execute("SELECT * FROM materials")

materials = cursor.fetchall()

for material in materials:
    print(material)


# Close connection
connection.close()
