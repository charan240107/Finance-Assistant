import sqlite3

# Connect to database
conn = sqlite3.connect("finance.db")

# Create cursor
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    income REAL,
    food REAL,
    travel REAL,
    shopping REAL,
    entertainment REAL,
    medical REAL,
    others REAL,
    total REAL,
    balance REAL,
    saving REAL
)
""")

# Save changes
conn.commit()

# Close connection
conn.close()

print("Database Created Successfully!")