import sqlite3

# connect (will create retail.db if it doesn't exist)
conn = sqlite3.connect('retail.db')

# read your SQL script
with open('create_db.sql', 'r') as f:
    sql_script = f.read()

# execute all statements
conn.executescript(sql_script)
conn.commit()
conn.close()

print("Database created and populated successfully!")
