import sqlite3

# Connect to the SQLite Database
conn = sqlite3.connect('../refurbishment.db')
c = conn.cursor()

try:
    # Step 1: Drop the existing Inventory table
    c.execute('DROP TABLE IF EXISTS Inventory')

    # Step 2: Create a new Inventory table with Type reference
    c.execute('''
        CREATE TABLE IF NOT EXISTS Inventory (
            SerialNumber TEXT PRIMARY KEY,
            Description TEXT,
            Type TEXT,
            Condition TEXT,
            PurchasePrice REAL,
            SalePrice REAL,
            Quantity INTEGER,
            PurchaseDate DATE,
            Notes TEXT,
            FOREIGN KEY (Type) REFERENCES ItemTypes(TypeName)
        )
    ''')

    # Commit the changes
    conn.commit()

    print("Inventory table updated successfully.")
except Exception as e:
    conn.rollback()
    print("An error occurred:", str(e))
finally:
    # Close the connection
    conn.close()
