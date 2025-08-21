# reminders.py
import customtkinter as ctk
from datetime import datetime
import threading
import time

# Reminder settings
REMINDER_INTERVAL = 60 * 60  # ⏰ प्रत्येक 1 तासाने (सेकंदात)
RUNNING = False

def start_reminders(root, username):
    """✨ Start periodic reminder popups with style ✨"""
    global RUNNING
    RUNNING = True

    def reminder_loop():
        while RUNNING:
            time.sleep(REMINDER_INTERVAL)
            now = datetime.now().strftime("%H:%M")

            popup = ctk.CTkToplevel(root)
            popup.title("🔔 Habit Reminder")
            popup.geometry("350x180")
            popup.resizable(False, False)

            # Label
            ctk.CTkLabel(
                popup, 
                text=f"👋 Hi {username}!\n\n⏰ Time: {now}\n\nDon't forget your habits today! 🌟",
                font=ctk.CTkFont(size=15, weight="bold"),
                justify="center"
            ).pack(pady=15)

            # Button
            ctk.CTkButton(
                popup, 
                text="✅ Got it!", 
                command=popup.destroy, 
                corner_radius=20, 
                fg_color="#4CAF50", 
                hover_color="#388E3C"
            ).pack(pady=10)

    threading.Thread(target=reminder_loop, daemon=True).start()

def stop_reminders():
    """🛑 Stop reminder loop."""
    global RUNNING
    RUNNING = False
