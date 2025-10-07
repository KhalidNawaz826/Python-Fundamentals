import sqlite3

# Connecting to SQLite database (creates file if it doesn't exist)
conn = sqlite3.connect('orgdb.sqlite')
cur = conn.cursor()

# Dropping the table if it already exists to avoid duplication
cur.execute('DROP TABLE IF EXISTS Counts')

# Creating a new table for storing organization counts
cur.execute('CREATE TABLE Counts (org TEXT, count INTEGER)')

# Asking user for file name input
fname = input("Enter file name: ")
if len(fname) < 1: 
    fname = "mbox.txt"  # Default file if no input is given

# Opening the file
fh = open(fname)

# Processing each line in the file
for line in fh:
    if not line.startswith('From: '): 
        continue
    pieces = line.split()
    email = pieces[1]
    org = email.split('@')[1]  # Extracting the domain name (organization)

    # Checking if the organization already exists in the database
    cur.execute('SELECT count FROM Counts WHERE org = ?', (org,))
    row = cur.fetchone()

    if row is None:
        cur.execute('INSERT INTO Counts (org, count) VALUES (?, 1)', (org,))
    else:
        cur.execute('UPDATE Counts SET count = count + 1 WHERE org = ?', (org,))

# Commit changes to the database **after processing all lines** (performance optimization)
conn.commit()

# Query to get the top 10 organizations by count
sqlstr = 'SELECT org, count FROM Counts ORDER BY count DESC LIMIT 10'

print("\nTop 10 Organizations:")
for row in cur.execute(sqlstr):
    print(row[0], row[1])

# Closing the connection
cur.close()
