# reminders.py
import customtkinter as ctk
from datetime import datetime
import threading
import time

# Reminder settings
REMINDER_INTERVAL = 60 * 60  # प्रत्येक 1 तासाने (सेकंदात)
RUNNING = False

def start_reminders(root, username):
    """Start periodic reminder popups."""
    global RUNNING
    RUNNING = True

    def reminder_loop():
        while RUNNING:
            time.sleep(REMINDER_INTERVAL)
            now = datetime.now().strftime("%H:%M")
            root.after(0, lambda: ctk.CTkToplevel(root))
            popup = ctk.CTkToplevel(root)
            popup.title("Habit Reminder")
            popup.geometry("300x150")
            ctk.CTkLabel(
                popup, 
                text=f"Hi {username}!\nDon't forget to complete your habits today.",
                font=ctk.CTkFont(size=14)
            ).pack(pady=20)
            ctk.CTkButton(popup, text="OK", command=popup.destroy).pack(pady=10)

    threading.Thread(target=reminder_loop, daemon=True).start()

def stop_reminders():
    """Stop reminder loop."""
    global RUNNING
    RUNNING = False
