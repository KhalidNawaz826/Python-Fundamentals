import sqlite3
connect = sqlite3.connect('emaildb.sqlite')
curser = connect.cursor()

curser.execute('DROP TABLE IF EXISTS counts')
curser.execute('CREATE TABLE counts(email TEXT, count INTEGER)')

fname = input("Enter file name: ")
if (len(fname) < 1): fname='data.txt'
fh = open(fname)
for line in fh:
    if not line.startswith('From: '): continue
    pieces = line.split()
    email = pieces[1]
    curser.execute('SELECT count FROM counts WHERE email=?', (email,))
    row = curser.fetchone()
    if row is None:
        curser.execute('INSERT INTO counts(email,count) VALUES(?,1)',(email,))
    else:
        curser.execute('UPDATE counts SET count=count + 1 WHERE email=?',(email,))
    connect.commit()

sqlstr = 'SELECT email,count FROM counts ORDER BY count DESC LIMIT 10'
for row in curser.execute(sqlstr):
    print(str(row[0]))
curser.close()