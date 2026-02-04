import socket
import sqlite3

db = sqlite3.connect("messages.db")
cur = db.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    client TEXT,
    message TEXT
)
""")
db.commit()

server = socket.socket()
server.bind(('', 5000))
server.listen(5)

print("Server running with DB support...")

while True:
    conn, addr = server.accept()
    msg = conn.recv(1024).decode()

    cur.execute("INSERT INTO messages (client, message) VALUES (?, ?)",
                (str(addr), msg))
    db.commit()

    conn.send("Message stored in database".encode())
    conn.close()
