
import socket
import threading
import json
import sqlite3
import hashlib
import hmac
import os
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000
DB_NAME = "chat.db"

clients = {}
rooms = {}
lock = threading.Lock()

# ---------------- DATABASE ----------------
def init_db():
    with sqlite3.connect(DB_NAME) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                salt BLOB NOT NULL,
                password_hash BLOB NOT NULL
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                room TEXT NOT NULL,
                username TEXT NOT NULL,
                message TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        """)

def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        200000
    )

def register_user(username, password):
    salt = os.urandom(16)
    hashed = hash_password(password, salt)

    try:
        with sqlite3.connect(DB_NAME) as db:
            db.execute(
                "INSERT INTO users(username, salt, password_hash) VALUES (?, ?, ?)",
                (username, salt, hashed)
            )
        return True, "Registration successful."

    except sqlite3.IntegrityError:
        return False, "Username already exists."

def authenticate_user(username, password):
    with sqlite3.connect(DB_NAME) as db:
        row = db.execute(
            "SELECT salt, password_hash FROM users WHERE username=?",
            (username,)
        ).fetchone()

    if not row:
        return False

    salt, stored_hash = row
    entered_hash = hash_password(password, salt)

    return hmac.compare_digest(stored_hash, entered_hash)

def save_message(room, username, message, timestamp):
    with sqlite3.connect(DB_NAME) as db:
        db.execute(
            "INSERT INTO messages(room, username, message, timestamp) VALUES (?, ?, ?, ?)",
            (room, username, message, timestamp)
        )

def get_history(room):
    with sqlite3.connect(DB_NAME) as db:
        rows = db.execute(
            """
            SELECT username, message, timestamp
            FROM messages
            WHERE room=?
            ORDER BY id DESC
            LIMIT 50
            """,
            (room,)
        ).fetchall()

    rows.reverse()
    return rows

# ---------------- NETWORK HELPERS ----------------
def send_packet(sock, data):
    encoded = json.dumps(data) + "\n"
    sock.sendall(encoded.encode("utf-8"))

def broadcast(room, data):
    with lock:
        recipients = list(rooms.get(room, set()))

    for sock in recipients:
        try:
            send_packet(sock, data)
        except OSError:
            pass

def remove_client(sock, username, room):
    with lock:
        clients.pop(sock, None)

        if room:
            rooms.get(room, set()).discard(sock)

            if not rooms.get(room):
                rooms.pop(room, None)

    if username and room:
        broadcast(room, {
            "type": "system",
            "message": f"{username} disconnected."
        })

# ---------------- CLIENT HANDLER ----------------
def handle_client(sock, address):
    username = None
    room = None

    try:
        file = sock.makefile("r", encoding="utf-8")

        while True:
            line = file.readline()

            if not line:
                break

            try:
                data = json.loads(line)
            except json.JSONDecodeError:
                send_packet(sock, {
                    "type": "error",
                    "message": "Invalid message format."
                })
                continue

            action = data.get("action")

            # -------- REGISTER --------
            if action == "register":
                user = data.get("username", "").strip()
                password = data.get("password", "")

                if not user or not password:
                    send_packet(sock, {
                        "type": "auth",
                        "success": False,
                        "message": "Enter a username and password."
                    })
                    continue

                if len(user) > 20 or len(password) > 128:
                    send_packet(sock, {
                        "type": "auth",
                        "success": False,
                        "message": "Username or password is too long."
                    })
                    continue

                success, msg = register_user(user, password)

                send_packet(sock, {
                    "type": "auth",
                    "success": success,
                    "message": msg
                })

            # -------- LOGIN --------
            elif action == "login":
                user = data.get("username", "").strip()
                password = data.get("password", "")

                if not user or not password:
                    send_packet(sock, {
                        "type": "auth",
                        "success": False,
                        "message": "Enter your username and password."
                    })
                    continue

                if len(user) > 20 or len(password) > 128:
                    send_packet(sock, {
                        "type": "auth",
                        "success": False,
                        "message": "Username or password is too long."
                    })
                    continue

                if authenticate_user(user, password):
                    username = user

                    send_packet(sock, {
                        "type": "auth",
                        "success": True,
                        "message": "Login successful."
                    })

                else:
                    send_packet(sock, {
                        "type": "auth",
                        "success": False,
                        "message": "Incorrect username or password."
                    })

            # -------- JOIN ROOM --------
            elif action == "join":
                if not username:
                    send_packet(sock, {
                        "type": "error",
                        "message": "Login first."
                    })
                    continue

                new_room = data.get("room", "").strip()

                if not new_room or len(new_room) > 30:
                    send_packet(sock, {
                        "type": "error",
                        "message": "Room name must be 1 to 30 characters."
                    })
                    continue

                if room:
                    remove_client(sock, username, room)

                room = new_room

                with lock:
                    rooms.setdefault(room, set()).add(sock)
                    clients[sock] = username

                history = get_history(room)

                send_packet(sock, {
                    "type": "history",
                    "room": room,
                    "messages": [
                        {
                            "username": row[0],
                            "message": row[1],
                            "timestamp": row[2]
                        }
                        for row in history
                    ]
                })

                broadcast(room, {
                    "type": "system",
                    "message": f"{username} joined {room}."
                })

            # -------- SEND MESSAGE --------
            elif action == "message":
                if not username or not room:
                    send_packet(sock, {
                        "type": "error",
                        "message": "Join a room before chatting."
                    })
                    continue

                message = data.get("message", "").strip()

                if not message:
                    continue

                if len(message) > 2000:
                    send_packet(sock, {
                        "type": "error",
                        "message": "Message is too long."
                    })
                    continue

                timestamp = datetime.now().strftime("%H:%M")

                save_message(room, username, message, timestamp)

                broadcast(room, {
                    "type": "message",
                    "username": username,
                    "message": message,
                    "timestamp": timestamp
                })

            # -------- DISCONNECT --------
            elif action == "leave":
                break

    except (ConnectionError, OSError, ValueError):
        pass

    finally:
        remove_client(sock, username, room)

        try:
            sock.close()
        except OSError:
            pass

        print(f"Connection closed: {address}")

# ---------------- SERVER START ----------------
def start_server():
    init_db()

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind((HOST, PORT))
    server.listen()

    print("=" * 40)
    print("CHAT APPLICATION SERVER")
    print("=" * 40)
    print(f"Listening on {HOST}:{PORT}")
    print("Waiting for clients...")
    print("Press Ctrl+C to stop.")
    print("=" * 40)

    try:
        while True:
            sock, address = server.accept()

            print(f"New connection: {address}")

            threading.Thread(
                target=handle_client,
                args=(sock, address),
                daemon=True
            ).start()

    except KeyboardInterrupt:
        print("\nServer shutting down.")

    finally:
        server.close()

if __name__ == "__main__":
    start_server()