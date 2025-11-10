import sqlite3

# Step 1: Connect to the database (creates it if it doesn't exist)
conn = sqlite3.connect("example.db")

# Step 2: Create a cursor object
cursor = conn.cursor()

# Step 3: Create a table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    grade TEXT
)
""")

print("Table created successfully.")

# Step 4: Insert data into the table
cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", ("Alice", 20, "A"))
cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", ("Bob", 22, "B"))
cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", ("Charlie", 19, "A"))

# Commit the changes to save data
conn.commit()
print("Data inserted successfully.")

# Step 5: Fetch and display data
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

print("\n--- Student Records ---")
for row in rows:
    print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Grade: {row[3]}")

conn.close()
print("\nDatabase connection closed.")