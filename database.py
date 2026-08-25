import sqlite3

DB_NAME = "gt7.db"


def connect():
    return sqlite3.connect(DB_NAME)


def setup():
    conn = connect()
    c = conn.cursor()

    # Fahrer
    c.execute("""
    CREATE TABLE IF NOT EXISTS drivers (
        user_id INTEGER PRIMARY KEY,
        name TEXT,
        klasse TEXT,
        points INTEGER DEFAULT 0
    )
    """)

    # Rennen
    c.execute("""
    CREATE TABLE IF NOT EXISTS races (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT
    )
    """)

    # Teilnehmer
    c.execute("""
    CREATE TABLE IF NOT EXISTS race_participants (
        race_id INTEGER,
        user_id INTEGER
    )
    """)

    conn.commit()
    conn.close()


# -------------------------
# DRIVER
# -------------------------
def add_driver(user_id, name, klasse):
    conn = connect()
    c = conn.cursor()

    c.execute("""
    INSERT OR REPLACE INTO drivers (user_id, name, klasse)
    VALUES (?, ?, ?)
    """, (user_id, name, klasse))

    conn.commit()
    conn.close()


# -------------------------
# RACES
# -------------------------
def create_race(name):
    conn = connect()
    c = conn.cursor()

    c.execute("INSERT INTO races (name) VALUES (?)", (name,))
    race_id = c.lastrowid

    conn.commit()
    conn.close()

    return race_id


def add_participant(race_id, user_id):
    conn = connect()
    c = conn.cursor()

    c.execute("""
    INSERT INTO race_participants (race_id, user_id)
    VALUES (?, ?)
    """, (race_id, user_id))

    conn.commit()
    conn.close()


def remove_participant(race_id, user_id):
    conn = connect()
    c = conn.cursor()

    c.execute("""
    DELETE FROM race_participants
    WHERE race_id=? AND user_id=?
    """, (race_id, user_id))

    conn.commit()
    conn.close()


def get_participants(race_id):
    conn = connect()
    c = conn.cursor()

    c.execute("""
    SELECT user_id FROM race_participants
    WHERE race_id=?
    """, (race_id,))

    data = c.fetchall()
    conn.close()

    return [row[0] for row in data]
def get_standings():
    conn = connect()
    c = conn.cursor()

    c.execute("""
        SELECT name, points
        FROM drivers
        ORDER BY points DESC
    """)

    data = c.fetchall()
    conn.close()
    return data
