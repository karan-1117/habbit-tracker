# gamification.py
import math
from user_data import save_users, load_users

# Load existing users
users = load_users()

def add_xp(username, amount):
    """Add XP to the user and update level."""
    if username not in users:
        return
    users[username].setdefault("xp", 0)
    users[username]["xp"] += amount
    if users[username]["xp"] < 0:
        users[username]["xp"] = 0
    update_level(username)
    save_users(users)

def update_level(username):
    """Update user level based on XP."""
    xp = users[username].get("xp", 0)
    level = math.floor(xp / 100)
    users[username]["level"] = level
    save_users(users)

def get_badges(username, streak):
    """Return badge based on streak."""
    badges = users[username].setdefault("badges", [])
    if streak >= 30 and "Gold" not in badges:
        badges.append("Gold")
    elif streak >= 7 and "Bronze" not in badges:
        badges.append("Bronze")
    save_users(users)
    return badges

def get_user_stats(username):
    """Return XP, Level, Badges."""
    xp = users[username].get("xp", 0)
    level = users[username].get("level", 0)
    badges = users[username].get("badges", [])
    return xp, level, badges
