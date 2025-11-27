# user_manager.py
import json
import os

USER_DIR = "user_data"
USER_FILE = os.path.join(USER_DIR, "users.json")

class UserManager:
    def __init__(self):
        os.makedirs(USER_DIR, exist_ok=True)
        if not os.path.exists(USER_FILE):
            # init with an example user (change/remove for production)
            sample = {"users": {"demo": {"password": "demo", "name": "Demo User", "age": 65}}}
            with open(USER_FILE, "w") as f:
                json.dump(sample, f, indent=2)
        with open(USER_FILE, "r") as f:
            self.data = json.load(f)

    def verify(self, username, password):
        users = self.data.get("users", {})
        return username in users and users[username]["password"] == password

    def get_user(self, username):
        return self.data.get("users", {}).get(username)

    def add_user(self, username, password, name="", age=None):
        users = self.data.setdefault("users", {})
        if username in users:
            raise ValueError("User exists")
        users[username] = {"password": password, "name": name, "age": age}
        with open(USER_FILE, "w") as f:
            json.dump(self.data, f, indent=2)
