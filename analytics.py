# analytics.py
import matplotlib.pyplot as plt
from collections import Counter
from datetime import datetime

def show_category_pie_chart(habits):
    """Show Pie Chart of habits per category."""
    if not habits:
        print("No habits to show.")
        return

    categories = [h.get("category", "Other") for h in habits]
    counts = Counter(categories)

    plt.figure(figsize=(6, 6))
    plt.pie(
        counts.values(),
        labels=counts.keys(),
        autopct='%1.1f%%',
        startangle=90,
        shadow=True
    )
    plt.title("Habits by Category", fontsize=14)
    plt.axis("equal")  # Circle shape
    plt.show()

def show_productivity_trend(habits):
    """Show Line Chart of productivity over time."""
    date_counts = {}
    for h in habits:
        for date in h.get("log", []):
            date_counts[date] = date_counts.get(date, 0) + 1

    if not date_counts:
        print("No completed habit data.")
        return

    dates = sorted(date_counts.keys(), key=lambda d: datetime.strptime(d, "%Y-%m-%d"))
    counts = [date_counts[d] for d in dates]

    # Convert strings to datetime for better plotting
    date_objects = [datetime.strptime(d, "%Y-%m-%d") for d in dates]

    plt.figure(figsize=(8, 5))
    plt.plot(date_objects, counts, marker='o', color='blue', linewidth=2)
    plt.xticks(rotation=45)
    plt.xlabel("Date", fontsize=12)
    plt.ylabel("Habits Completed", fontsize=12)
    plt.title("Productivity Trend", fontsize=14)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.show()
