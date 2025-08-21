import customtkinter as ctk
from tkinter import messagebox, simpledialog, ttk
from datetime import datetime
import matplotlib.pyplot as plt
import random
from constants import QUOTES
from user_data import load_habits, save_habits, get_habit_file
from gamification import add_xp, get_badges, get_user_stats
from analytics import show_category_pie_chart, show_productivity_trend
from reminders import start_reminders, stop_reminders
from theme_manager import apply_theme, THEMES

current_user = ""
habits = []
FILE = ""

# GUI variables
root = None
habit_var = None
category_var = None
search_var = None
progress_var = None
progress_label = None
welcome_label = None
tree = None

def start_app(username):
    global root, habit_var, category_var, search_var, progress_var
    global habits, tree, progress_label, welcome_label, FILE, current_user

    current_user = username
    FILE = get_habit_file(current_user)
    habits = load_habits(FILE)

    # -------------------------
    # Theme
    # -------------------------
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
    root = ctk.CTk()
    root.title("Habit Tracker")
    root.geometry("850x600")

    # -------------------------
    # Daily motivational quote
    # -------------------------
    messagebox.showinfo("💡 Daily Motivation", random.choice(QUOTES))

    # -------------------------
    # Variables
    # -------------------------
    habit_var = ctk.StringVar()
    category_var = ctk.StringVar(value="Health")
    search_var = ctk.StringVar()
    progress_var = ctk.DoubleVar()

    # -------------------------
    # Welcome label
    # -------------------------
    welcome_label = ctk.CTkLabel(
        root,
        text=f"👋 Welcome, {current_user}!",
        font=ctk.CTkFont(size=16, weight="bold")
    )
    welcome_label.pack(pady=5)

    xp, level, badges = get_user_stats(current_user)
    stats_label = ctk.CTkLabel(
        root,
        text=f"⭐ {xp} | 🏆 {level} | 🎖 {', '.join(badges) if badges else 'None'}"
    )
    stats_label.pack(pady=2)

    # -------------------------
    # Input frame
    # -------------------------
    input_frame = ctk.CTkFrame(root)
    input_frame.pack(pady=10)

    ctk.CTkLabel(input_frame, text="📝 Enter Habit:").grid(row=0, column=0)
    ctk.CTkEntry(input_frame, textvariable=habit_var, width=200).grid(row=0, column=1, padx=5)
    ctk.CTkLabel(input_frame, text="📂 Category:").grid(row=0, column=2)
    ctk.CTkComboBox(input_frame, variable=category_var,
                    values=["Health", "Study", "Skill", "Work"]).grid(row=0, column=3)
    ctk.CTkButton(input_frame, text="➕ Add", command=add_habit).grid(row=0, column=4, padx=5)

    # Search
    ctk.CTkLabel(input_frame, text="🔍 Search:").grid(row=1, column=0, pady=5)
    ctk.CTkEntry(input_frame, textvariable=search_var, width=200).grid(row=1, column=1, padx=5)
    ctk.CTkButton(input_frame, text="🔄 Refresh", command=refresh_table).grid(row=1, column=2)
    search_var.trace_add("write", lambda *args: refresh_table())

    # -------------------------
    # Table
    # -------------------------
    tree = ttk.Treeview(root, columns=("Index", "Habit", "Status", "Date", "Category", "Streak"), show="headings")
    for col in tree["columns"]:
        tree.heading(col, text=col)
    tree.pack(fill="both", expand=True, padx=10, pady=10)

    # -------------------------
    # Action buttons
    # -------------------------
    from calendar_view import open_calendar
    action_frame = ctk.CTkFrame(root)
    action_frame.pack(pady=5)

    ctk.CTkButton(action_frame, text="✅ Mark Done", command=mark_done).grid(row=0, column=0, padx=5)
    ctk.CTkButton(action_frame, text="🗑 Delete", command=delete_habit).grid(row=0, column=1, padx=5)
    ctk.CTkButton(action_frame, text="✏️ Edit", command=edit_habit).grid(row=0, column=2, padx=5)
    ctk.CTkButton(action_frame, text="📊 Stats", command=show_stats).grid(row=0, column=3, padx=5)
    ctk.CTkButton(action_frame, text="🔓 Logout", command=logout).grid(row=0, column=4, padx=5)
    ctk.CTkButton(action_frame, text="📅 Calendar", command=lambda: open_calendar(current_user, habits)).grid(row=0, column=5, padx=5)
    ctk.CTkButton(action_frame, text="📊 Category Chart", command=lambda: show_category_pie_chart(habits)).grid(row=0, column=6, padx=5)
    ctk.CTkButton(action_frame, text="📈 Productivity", command=lambda: show_productivity_trend(habits)).grid(row=0, column=7, padx=5)

    # Theme change dropdown
    theme_combo = ctk.CTkComboBox(action_frame, values=list(THEMES.keys()), command=apply_theme)
    theme_combo.grid(row=0, column=8, padx=5)
    theme_combo.set("Light")

    # -------------------------
    # Progress bar
    # -------------------------
    progress_frame = ctk.CTkFrame(root)
    progress_frame.pack(pady=5)
    ctk.CTkLabel(progress_frame, text="📊 Progress:").pack(side="left")
    progress_label = ctk.CTkLabel(progress_frame, text="0%")
    progress_label.pack(side="left", padx=5)
    progressbar = ctk.CTkProgressBar(progress_frame, variable=progress_var, width=200)
    progressbar.pack(side="left", padx=5)

    # Start reminders
    start_reminders(root, current_user)

    refresh_table()
    root.mainloop()


def add_habit():
    global habits
    habit = habit_var.get().strip()
    category = category_var.get()
    if habit:
        habits.append({
            "habit": habit,
            "status": "Not Done",
            "date": datetime.now().strftime("%Y-%m-%d"),
            "category": category,
            "streak": 0,
            "last_done_date": "",
            "log": []  # ✅ Add empty log list when habit is created
        })
        save_habits(FILE, habits)
        refresh_table()
        habit_var.set("")
    else:
        messagebox.showwarning("Input", "Enter habit name.")

def mark_done():
    global habits
    selected = tree.selection()
    if selected:
        idx = int(tree.index(selected[0]))
        today = datetime.now().strftime("%Y-%m-%d")
        last = habits[idx].get("last_done_date")

        if last:
            diff = (datetime.strptime(today, "%Y-%m-%d") - datetime.strptime(last, "%Y-%m-%d")).days
            if diff == 1:
                habits[idx]["streak"] += 1
                add_xp(current_user, 10)
            elif diff > 1:
                habits[idx]["streak"] = 1
                add_xp(current_user, -5)
        else:
            habits[idx]["streak"] = 1
            add_xp(current_user, 10)

        habits[idx]["last_done_date"] = today
        habits[idx]["status"] = "✅ Done"

        # ✅ Log मध्ये तारीख सेव्ह करणे
        if "log" not in habits[idx]:
            habits[idx]["log"] = []
        if today not in habits[idx]["log"]:
            habits[idx]["log"].append(today)

        # Badges check
        badges = get_badges(current_user, habits[idx]["streak"])
        if badges:
            messagebox.showinfo("Badge Earned!", f"You earned badges: {', '.join(badges)}")

        save_habits(FILE, habits)
        refresh_table()
    else:
        messagebox.showwarning("Select", "Select a habit to mark done.")

def delete_habit():
    global habits
    selected = tree.selection()
    if selected:
        idx = int(tree.index(selected[0]))
        habits.pop(idx)
        save_habits(FILE, habits)
        refresh_table()

def edit_habit():
    global habits
    selected = tree.selection()
    if selected:
        idx = int(tree.index(selected[0]))
        new_name = simpledialog.askstring("Edit Habit", "Enter new habit name:", initialvalue=habits[idx]["habit"])
        if new_name:
            habits[idx]["habit"] = new_name.strip()
            save_habits(FILE, habits)
            refresh_table()

def show_stats():
    total = len(habits)
    done = sum(1 for h in habits if h["status"] == "✅ Done")
    not_done = total - done
    messagebox.showinfo("Stats", f"Total Habits: {total}\n✅ Done: {done}\n❌ Not Done: {not_done}")

def refresh_table():
    tree.delete(*tree.get_children())
    search = search_var.get().lower()
    for i, h in enumerate(habits):
        if search in h["habit"].lower():
            tree.insert("", "end", iid=i, values=(i + 1, h["habit"], h["status"], h.get("date", ""), h.get("category", ""), h.get("streak", 0)))
    update_progress()

def update_progress():
    total = len(habits)
    done = sum(1 for h in habits if h["status"] == "✅ Done")
    progress_percent = int((done / total) * 100) if total > 0 else 0
    progress_var.set(progress_percent / 100)
    progress_label.configure(text=f"{progress_percent}%")

def logout():
    stop_reminders()
    root.destroy()
    from login import login_page
    login_page()
