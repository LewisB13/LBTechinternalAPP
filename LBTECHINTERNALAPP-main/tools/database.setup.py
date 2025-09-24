import sqlite3

# Connect to the SQLite Database
conn = sqlite3.connect('../refurbishment.db')
c = conn.cursor()

# Step 1: Check if the Inventory_old table exists and drop it if it does
c.execute('DROP TABLE IF EXISTS Inventory_old')

# Step 2: Rename the Inventory table to Inventory_old
c.execute('ALTER TABLE Inventory RENAME TO Inventory_old')

# Step 3: Create a new Inventory table with the updated schema
c.execute('''CREATE TABLE IF NOT EXISTS Inventory (
               SerialNumber TEXT PRIMARY KEY,
               Description TEXT,
               Type TEXT,
               Condition TEXT,
               PurchasePrice REAL,
               SalePrice REAL,
               Quantity INTEGER,
               PurchaseDate DATE,
               Notes TEXT,
               ItemTypeID INTEGER
             )''')

# Step 4: Copy data from the Inventory_old table to the new Inventory table
c.execute('''INSERT INTO Inventory (SerialNumber, Description, Type, Condition, PurchasePrice, SalePrice, Quantity, PurchaseDate, Notes, ItemTypeID)
              SELECT SerialNumber, Description, Type, Condition, PurchasePrice, SalePrice, Quantity, PurchaseDate, Notes, 1 FROM Inventory_old''')

# Step 5: Drop the Inventory_old table
c.execute('DROP TABLE IF EXISTS Inventory_old')

# Commit Changes and Close Connection
conn.commit()
conn.close()

print("Database schema updated successfully.")
