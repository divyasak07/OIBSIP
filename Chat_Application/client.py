
import tkinter as tk
from tkinter import ttk, messagebox
import socket
import threading
import json
import queue

HOST = "127.0.0.1"
PORT = 5000

BG = "#F4F6F8"
NAVY = "#182C40"
TEAL = "#2A9D8F"
WHITE = "#FFFFFF"
MUTED = "#8192A5"
LIGHT = "#E5EEF2"

EMOJI = {
    ":smile:": "😊",
    ":heart:": "❤️",
    ":laugh:": "😂",
    ":thumbsup:": "👍",
    ":sad:": "😢",
    ":wave:": "👋",
    ":fire:": "🔥",
    ":star:": "⭐",
    ":wink:": "😉",
    ":cool:": "😎",
}

def convert_emoji(message):
    for code, emoji in EMOJI.items():
        message = message.replace(code, emoji)
    return message

class ChatClient:
    def __init__(self, root):
        self.root = root
        self.root.title("Connectly | Chat")
        self.root.geometry("850x650")
        self.root.minsize(700, 550)
        self.root.configure(bg=BG)

        self.sock = None
        self.username = ""
        self.room = ""
        self.connected = False

        self.incoming = queue.Queue()
        self.auth_pending = False

        self.create_ui()
        self.connect_server()

        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.root.after(100, self.process_queue)

    # ---------------- CONNECTION ----------------
    def connect_server(self):
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((HOST, PORT))
            self.connected = True

            threading.Thread(
                target=self.receive_loop,
                daemon=True
            ).start()

        except OSError:
            self.connected = False
            messagebox.showerror(
                "Connection Error",
                "Could not connect to the server.\n"
                "Start server.py first."
            )

    def send_packet(self, data):
        if not self.connected:
            return

        try:
            packet = json.dumps(data) + "\n"
            self.sock.sendall(packet.encode("utf-8"))

        except OSError:
            self.incoming.put({
                "type": "error",
                "message": "Connection lost."
            })

    def receive_loop(self):
        try:
            file = self.sock.makefile("r", encoding="utf-8")

            while True:
                line = file.readline()

                if not line:
                    break

                try:
                    data = json.loads(line)
                    self.incoming.put(data)
                except json.JSONDecodeError:
                    continue

        except (OSError, ValueError):
            pass

        finally:
            self.incoming.put({
                "type": "disconnect",
                "message": "Server connection closed."
            })

    # ---------------- UI ----------------
    def create_ui(self):
        header = tk.Frame(self.root, bg=NAVY, height=90)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="CONNECTLY",
            bg=NAVY,
            fg=WHITE,
            font=("Segoe UI", 22, "bold")
        ).pack(pady=(15, 3))

        tk.Label(
            header,
            text="Real-time Python Chat",
            bg=NAVY,
            fg="#B8D5DD",
            font=("Segoe UI", 10)
        ).pack()

        self.main_frame = tk.Frame(self.root, bg=BG)
        self.main_frame.pack(fill="both", expand=True)

        self.create_login_screen()

    # ---------------- LOGIN SCREEN ----------------
    def create_login_screen(self):
        self.login_frame = tk.Frame(
            self.main_frame,
            bg=BG
        )
        self.login_frame.pack(fill="both", expand=True)

        card = tk.Frame(
            self.login_frame,
            bg=WHITE,
            padx=40,
            pady=30
        )
        card.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(
            card,
            text="Welcome to Connectly",
            bg=WHITE,
            fg=NAVY,
            font=("Segoe UI", 20, "bold")
        ).pack(pady=(0, 8))

        tk.Label(
            card,
            text="Register or log in to start chatting",
            bg=WHITE,
            fg=MUTED,
            font=("Segoe UI", 10)
        ).pack(pady=(0, 20))

        tk.Label(
            card,
            text="Username",
            bg=WHITE,
            fg=NAVY,
            anchor="w"
        ).pack(fill="x")

        self.username_entry = ttk.Entry(
            card,
            width=32
        )
        self.username_entry.pack(pady=(5, 15))

        tk.Label(
            card,
            text="Password",
            bg=WHITE,
            fg=NAVY,
            anchor="w"
        ).pack(fill="x")

        self.password_entry = ttk.Entry(
            card,
            width=32,
            show="*"
        )
        self.password_entry.pack(pady=(5, 15))

        tk.Button(
            card,
            text="LOGIN",
            bg=TEAL,
            fg=WHITE,
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            command=lambda: self.authenticate("login"),
            cursor="hand2"
        ).pack(fill="x", pady=5, ipady=8)

        tk.Button(
            card,
            text="CREATE ACCOUNT",
            bg=NAVY,
            fg=WHITE,
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            command=lambda: self.authenticate("register"),
            cursor="hand2"
        ).pack(fill="x", pady=5, ipady=8)

        tk.Label(
            card,
            text="Messages are stored on the server database.",
            bg=WHITE,
            fg=MUTED,
            font=("Segoe UI", 9)
        ).pack(pady=(15, 0))

    # ---------------- AUTHENTICATION ----------------
    def authenticate(self, action):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showwarning(
                "Missing Information",
                "Enter username and password."
            )
            return

        if len(username) > 20 or len(password) > 128:
            messagebox.showwarning(
                "Invalid Input",
                "Username or password is too long."
            )
            return

        self.auth_pending = True

        self.send_packet({
            "action": action,
            "username": username,
            "password": password
        })

    # ---------------- CHAT SCREEN ----------------
    def create_chat_screen(self):
        self.login_frame.destroy()

        self.chat_frame = tk.Frame(
            self.main_frame,
            bg=BG
        )
        self.chat_frame.pack(fill="both", expand=True)

        # Room section
        room_bar = tk.Frame(
            self.chat_frame,
            bg=WHITE,
            padx=15,
            pady=10
        )
        room_bar.pack(fill="x")

        tk.Label(
            room_bar,
            text="ROOM",
            bg=WHITE,
            fg=NAVY,
            font=("Segoe UI", 10, "bold")
        ).pack(side="left")

        self.room_entry = ttk.Entry(
            room_bar,
            width=20
        )
        self.room_entry.pack(side="left", padx=10)
        self.room_entry.insert(0, "general")

        tk.Button(
            room_bar,
            text="JOIN ROOM",
            command=self.join_room,
            bg=TEAL,
            fg=WHITE,
            relief="flat"
        ).pack(side="left", padx=5)

        self.room_label = tk.Label(
            room_bar,
            text="No room joined",
            bg=WHITE,
            fg=MUTED,
            font=("Segoe UI", 10)
        )
        self.room_label.pack(side="right")

        # Message display
        display_frame = tk.Frame(
            self.chat_frame,
            bg=WHITE,
            padx=10,
            pady=10
        )
        display_frame.pack(fill="both", expand=True, padx=15, pady=10)

        self.chat_display = tk.Text(
            display_frame,
            wrap="word",
            state="disabled",
            font=("Segoe UI", 11),
            bg=WHITE,
            fg=NAVY,
            relief="flat"
        )
        self.chat_display.pack(fill="both", expand=True)

        self.chat_display.tag_config(
            "system",
            foreground=MUTED
        )

        self.chat_display.tag_config(
            "mine",
            foreground=TEAL
        )

        self.chat_display.tag_config(
            "other",
            foreground=NAVY
        )

        # Message input
        input_frame = tk.Frame(
            self.chat_frame,
            bg=BG,
            padx=15,
            pady=10
        )
        input_frame.pack(fill="x")

        self.message_entry = ttk.Entry(
            input_frame,
            font=("Segoe UI", 11)
        )
        self.message_entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 10),
            ipady=7
        )

        self.message_entry.bind(
            "<Return>",
            lambda event: self.send_message()
        )

        tk.Button(
            input_frame,
            text="SEND",
            bg=TEAL,
            fg=WHITE,
            relief="flat",
            font=("Segoe UI", 10, "bold"),
            command=self.send_message,
            cursor="hand2"
        ).pack(side="right", padx=5, ipady=5, ipadx=15)

        tk.Label(
            self.chat_frame,
            text="Try :smile:  :heart:  :laugh:  :thumbsup:  :wave:",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 9)
        ).pack(pady=(0, 10))

        self.message_entry.focus_set()

    # ---------------- ROOM ----------------
    def join_room(self):
        room = self.room_entry.get().strip()

        if not room:
            messagebox.showwarning(
                "Room",
                "Enter a room name."
            )
            return

        if len(room) > 30:
            messagebox.showwarning(
                "Room",
                "Room name is too long."
            )
            return

        self.send_packet({
            "action": "join",
            "room": room
        })

    # ---------------- MESSAGE ----------------
    def send_message(self):
        message = self.message_entry.get().strip()

        if not message or not self.room:
            return

        self.send_packet({
            "action": "message",
            "message": message
        })

        self.message_entry.delete(0, tk.END)

    # ---------------- DISPLAY ----------------
    def append_message(self, text, tag="other"):
        self.chat_display.config(state="normal")

        self.chat_display.insert(
            tk.END,
            text + "\n",
            tag
        )

        self.chat_display.see(tk.END)
        self.chat_display.config(state="disabled")

    def display_chat_message(self, data):
        username = data.get("username", "")
        message = convert_emoji(data.get("message", ""))
        timestamp = data.get("timestamp", "")

        if username == self.username:
            tag = "mine"
        else:
            tag = "other"

        self.append_message(
            f"[{timestamp}] {username}: {message}",
            tag
        )

        if username != self.username:
            if not self.root.focus_get():
                self.root.bell()

            self.root.title(
                f"Connectly | {self.room} | New message"
            )

    # ---------------- QUEUE ----------------
    def process_queue(self):
        try:
            while True:
                data = self.incoming.get_nowait()
                msg_type = data.get("type")

                if msg_type == "auth":
                    self.auth_pending = False

                    if data.get("success"):
                        self.username = self.username_entry.get().strip()
                        self.create_chat_screen()
                        self.join_room()
                    else:
                        messagebox.showinfo(
                            "Authentication",
                            data.get("message", "")
                        )

                elif msg_type == "history":
                    self.room = data.get("room", "")
                    self.room_label.config(
                        text=f"Room: {self.room}"
                    )

                    self.root.title(
                        f"Connectly | {self.room}"
                    )

                    self.chat_display.config(state="normal")
                    self.chat_display.delete("1.0", tk.END)
                    self.chat_display.config(state="disabled")

                    for item in data.get("messages", []):
                        self.display_chat_message(item)

                    self.append_message(
                        f"Joined room: {self.room}",
                        "system"
                    )

                elif msg_type == "message":
                    self.display_chat_message(data)

                elif msg_type == "system":
                    self.append_message(
                        "[SYSTEM] " + data.get("message", ""),
                        "system"
                    )

                elif msg_type == "error":
                    messagebox.showwarning(
                        "Chat Error",
                        data.get("message", "")
                    )

                elif msg_type == "disconnect":
                    self.connected = False

                    if self.root.winfo_exists():
                        messagebox.showinfo(
                            "Disconnected",
                            data.get("message", "")
                        )

        except queue.Empty:
            pass

        if self.root.winfo_exists():
            self.root.title(
                f"Connectly | {self.room}"
            )
            self.root.after(100, self.process_queue)

    # ---------------- CLOSE ----------------
    def close(self):
        if self.connected:
            self.send_packet({"action": "leave"})
            self.connected = False

        try:
            if self.sock:
                self.sock.shutdown(socket.SHUT_RDWR)
                self.sock.close()
        except OSError:
            pass

        self.root.destroy()

# ---------------- RUN ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = ChatClient(root)
    root.mainloop()