import sqlite3
import csv

# Create database and tables
conn = sqlite3.connect('tracks.sqlite')
cur = conn.cursor()

cur.executescript('''
DROP TABLE IF EXISTS Artist;
DROP TABLE IF EXISTS Genre;
DROP TABLE IF EXISTS Album;
DROP TABLE IF EXISTS Track;

CREATE TABLE Artist (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name    TEXT UNIQUE
);

CREATE TABLE Genre (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name    TEXT UNIQUE
);

CREATE TABLE Album (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    artist_id  INTEGER,
    title   TEXT UNIQUE
);

CREATE TABLE Track (
    id  INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    title TEXT  UNIQUE,
    album_id  INTEGER,
    genre_id  INTEGER,
    len INTEGER, rating INTEGER, count INTEGER
);
''')

# Process CSV file
filename = 'tracks.txt'
with open(filename, newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    header = next(reader)  # Skip the header row

    for row in reader:
        if len(row) < 24:
            continue  # Skip rows that don't have enough columns

        # Extract relevant fields from the row
        name = row[1]
        artist = row[2]
        album = row[4]
        genre = row[5]
        length = int(row[8]) if row[8].isdigit() else 0
        rating = int(row[23]) if row[23].isdigit() else 0
        count = int(row[18]) if row[18].isdigit() else 0

        # Insert Artist and get artist_id
        cur.execute('INSERT OR IGNORE INTO Artist (name) VALUES (?)', (artist,))
        cur.execute('SELECT id FROM Artist WHERE name = ?', (artist,))
        artist_id = cur.fetchone()[0]

        # Insert Genre and get genre_id
        cur.execute('INSERT OR IGNORE INTO Genre (name) VALUES (?)', (genre,))
        cur.execute('SELECT id FROM Genre WHERE name = ?', (genre,))
        genre_id = cur.fetchone()[0]

        # Insert Album and get album_id
        cur.execute('''INSERT OR IGNORE INTO Album (title, artist_id)
                       VALUES (?, ?)''', (album, artist_id))
        cur.execute('SELECT id FROM Album WHERE title = ?', (album,))
        album_id = cur.fetchone()[0]

        # Insert Track
        cur.execute('''INSERT OR IGNORE INTO Track
                       (title, album_id, genre_id, len, rating, count)
                       VALUES (?, ?, ?, ?, ?, ?)''',
                    (name, album_id, genre_id, length, rating, count))

    conn.commit()

cur.close()
conn.close()