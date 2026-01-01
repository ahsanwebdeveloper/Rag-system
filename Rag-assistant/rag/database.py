import sqlite3

conn = sqlite3.connect("chat.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS chat (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    answer TEXT
)
""")
conn.commit()

def save_chat(q, a):
    cursor.execute("INSERT INTO chat (question, answer) VALUES (?,?)", (q, a))
    conn.commit()

def clear_chat():
    cursor.execute("DELETE FROM chat")
    conn.commit()
