# gamification.py
import math
from user_data import save_users, load_users

# Load existing users
users = load_users()


def add_xp(username, amount):
    """
    Add XP to the user and update their level.

    Args:
        username (str): The user's name.
        amount (int): The amount of XP to add.
    """
    if username not in users:
        return

    users[username].setdefault("xp", 0)
    users[username]["xp"] += amount

    if users[username]["xp"] < 0:
        users[username]["xp"] = 0

    update_level(username)
    save_users(users)


def update_level(username):
    """
    Update the user's level based on XP.

    Args:
        username (str): The user's name.
    """
    xp = users[username].get("xp", 0)
    level = math.floor(xp / 100)
    users[username]["level"] = level
    save_users(users)


def get_badges(username, streak):
    """
    Assign badges to users based on their streak.

    Args:
        username (str): The user's name.
        streak (int): Current streak count.

    Returns:
        list: List of user's badges with emoji.
    """
    badges = users[username].setdefault("badges", [])

    if streak >= 30 and "🥇 Gold" not in badges:
        badges.append("🥇 Gold")
    elif streak >= 7 and "🥉 Bronze" not in badges:
        badges.append("🥉 Bronze")

    save_users(users)
    return badges


def get_user_stats(username):
    """
    Retrieve the user's XP, level, and badges with emojis.

    Args:
        username (str): The user's name.

    Returns:
        tuple: (XP string, Level string, List of badges with emojis)
    """
    xp = users[username].get("xp", 0)
    level = users[username].get("level", 0)
    badges = users[username].get("badges", [])

    # Add emojis for fun display
    xp_display = f"⭐ XP: {xp}"
    level_display = f"🏆 Level: {level}"
    badges_display = [f"🎖 {b}" if not b.startswith(("🥇","🥉")) else b for b in badges]

    return xp_display, level_display, badges_display
