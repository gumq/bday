import sqlite3

conn = sqlite3.connect("bot.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS movies (
    name TEXT PRIMARY KEY,
    last_episode INTEGER
)
""")

def get_last_episode(name):
    cur.execute("SELECT last_episode FROM movies WHERE name=?", (name,))
    row = cur.fetchone()
    return row[0] if row else 0

def update_episode(name, ep):
    cur.execute("""
    INSERT INTO movies(name, last_episode)
    VALUES (?, ?)
    ON CONFLICT(name) DO UPDATE SET last_episode=excluded.last_episode
    """, (name, ep))
    conn.commit()