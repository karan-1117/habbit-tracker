import json
import os

USERS_FILE = "users.json"

def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    else:
        return {}

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=2)

def get_habit_file(username):
    return f"habits_{username}.json"

def load_habits(file):
    if file and os.path.exists(file):
        with open(file, "r") as f:
            return json.load(f)
    return []

def save_habits(file, habits):
    with open(file, "w") as f:
        json.dump(habits, f, indent=2)
