import sqlite3

# Replace 'your_database.db' with the path to your SQLite database file.
database_file = '../refurbishment.db'

# Connect to the SQLite database.
conn = sqlite3.connect(database_file)
cursor = conn.cursor()

# Get a list of all tables in the database.
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()


# Function to generate Markdown table for a given table name.
def generate_table_markdown(table_name):
    cursor.execute(f"PRAGMA table_info({table_name})")
    columns = cursor.fetchall()

    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()

    table_markdown = f"## {table_name}\n\n"

    # Generate table header
    header = [column[1] for column in columns]
    table_markdown += " | ".join(header) + "\n"
    table_markdown += " | ".join(["---" for _ in columns]) + "\n"

    # Generate table rows
    for row in rows:
        table_markdown += " | ".join([str(val) for val in row]) + "\n"

    table_markdown += "\n"
    return table_markdown


# Generate Markdown for each table in the database.
markdown_output = ""
for table in tables:
    table_name = table[0]
    markdown_output += generate_table_markdown(table_name)

# Close the database connection.
conn.close()

# Write the Markdown content to a file or print it.
output_file = 'database_schema.md'
with open(output_file, 'w') as f:
    f.write(markdown_output)

print(f"Markdown content has been written to {output_file}")
