
import sqlite3

# Connect to the database
connection = sqlite3.connect("database/sap_sales.db")

cursor = connection.cursor()

# Display available customers
print("\nAVAILABLE CUSTOMERS")

cursor.execute("SELECT * FROM customers")
customers = cursor.fetchall()

for customer in customers:
    print(customer)

# Get customer ID
customer_id = int(input("\nEnter Customer ID: "))

# Check whether customer exists
cursor.execute(
    "SELECT * FROM customers WHERE customer_id = ?",
    (customer_id,)
)

customer = cursor.fetchone()

if customer is None:
    print("Customer not found!")
    connection.close()
    exit()

# Display available materials
print("\nAVAILABLE MATERIALS")

cursor.execute("SELECT * FROM materials")
materials = cursor.fetchall()

for material in materials:
    print(material)

# Get material ID
material_id = int(input("\nEnter Material ID: "))

# Check whether material exists
cursor.execute(
    "SELECT * FROM materials WHERE material_id = ?",
    (material_id,)
)

material = cursor.fetchone()

if material is None:
    print("Material not found!")
    connection.close()
    exit()

# Get order quantity
quantity = int(input("\nEnter Order Quantity: "))

if quantity <= 0:
    print("Quantity must be greater than zero!")
    connection.close()
    exit()

# Calculate total amount
unit_price = material[2]
total_amount = quantity * unit_price

# Create Sales Order
cursor.execute("""
INSERT INTO sales_orders
(customer_id, material_id, quantity, total_amount, order_status)
VALUES (?, ?, ?, ?, ?)
""", (customer_id, material_id, quantity, total_amount, "Created"))

# Save order
connection.commit()

print("\nSALES ORDER CREATED SUCCESSFULLY!")

print("Customer:", customer[1])
print("Material:", material[1])
print("Quantity:", quantity)
print("Unit Price:", unit_price)
print("Total Amount:", total_amount)
print("Order Status: Created")

connection.close()
