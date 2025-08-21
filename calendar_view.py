import customtkinter as ctk
from tkcalendar import Calendar, DateEntry
from datetime import datetime, timedelta

def open_calendar(username, habits):
    """
    Show a calendar with habit completion history for the user.
    ✅ Green = Done, ❌ Red = Missed
    """

    # Create new window
    win = ctk.CTkToplevel()
    win.title(f"{username} - Habit Calendar")
    win.geometry("450x450")
    win.resizable(False, False)

    # Calendar widget with a sleek style
    cal = Calendar(
        win,
        selectmode="day",
        date_pattern="yyyy-mm-dd",
        background="white",
        disabledbackground="lightgray",
        bordercolor="gray",
        headersbackground="#4a90e2",
        normalbackground="white",
        foreground="black",
        weekendbackground="#f0f0f0",
        othermonthbackground="#e8f1fa",
        othermonthwebackground="#f2f6fc",
        weekendforeground="red",
    )
    cal.pack(pady=20, fill="both", expand=True)

    # Info label for color legend with emoji
    info_label = ctk.CTkLabel(
        win,
        text="✅ Green = Done    ❌ Red = Missed",
        font=("Arial", 12, "bold")
    )
    info_label.pack(pady=10)

    # Collect completed and missed dates
    completed_dates = set()
    missed_dates = set()

    for habit in habits:
        for date in habit.get("log", []):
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
    for date in completed_dates:
        cal.calevent_create(datetime.strptime(date, "%Y-%m-%d"), "Done", "done")
    for date in missed_dates:
        cal.calevent_create(datetime.strptime(date, "%Y-%m-%d"), "Missed", "missed")

    # Tag configuration with visually appealing colors
    cal.tag_config("done", background="#28a745", foreground="white")  # Green
    cal.tag_config("missed", background="#dc3545", foreground="white")  # Red

    # Run the window
    win.mainloop()
