import customtkinter as ctk
from tkcalendar import Calendar
from datetime import datetime, timedelta

def open_calendar(username, habits):
    """Show calendar with habit completion history for the user."""

    # (New Window)
    win = ctk.CTkToplevel()
    win.title(f"{username} - Habit Calendar")
    win.geometry("400x400")

    # Calendar widget
    cal = Calendar(win, selectmode="day", date_pattern="yyyy-mm-dd")
    cal.pack(pady=20, fill="both", expand=True)

    # Info label for color legend
    info_label = ctk.CTkLabel(win, text="✅ Green = Done, ❌ Red = Missed")
    info_label.pack(pady=5)

    # Get completed and missed dates
    completed_dates = set()
    missed_dates = set()

    for h in habits:
        for date in h.get("log", []):
            completed_dates.add(date)

    # Highlight missed dates up to today
    today = datetime.now().date()
    if completed_dates:
        start_date = min(datetime.strptime(d, "%Y-%m-%d").date() for d in completed_dates)
        delta_days = (today - start_date).days
        for i in range(delta_days + 1):
            day = start_date + timedelta(days=i)
            day_str = day.strftime("%Y-%m-%d")
            if day_str not in completed_dates:
                missed_dates.add(day_str)

    # Add events to calendar
    for d in completed_dates:
        cal.calevent_create(datetime.strptime(d, "%Y-%m-%d"), "Done", "done")
    for d in missed_dates:
        cal.calevent_create(datetime.strptime(d, "%Y-%m-%d"), "Missed", "missed")

    # Tag configuration
    cal.tag_config("done", background="green", foreground="white")
    cal.tag_config("missed", background="red", foreground="white")

    # Start event loop
    win.mainloop()
