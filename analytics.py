import matplotlib.pyplot as plt
from collections import Counter
from datetime import datetime

# ---- Pie Chart with stylish colors ----
def show_category_pie_chart(habits):
    if not habits:
        print("No habits to show.")
        return

    categories = [h.get("category", "Other") for h in habits]
    counts = Counter(categories)

    colors = plt.cm.Pastel1.colors  # Soft pastel colors for visual appeal

    plt.figure(figsize=(6, 6))
    plt.pie(
        counts.values(),
        labels=counts.keys(),
        autopct='%1.1f%%',
        startangle=140,
        shadow=True,
        colors=colors,
        wedgeprops={'edgecolor': 'black', 'linewidth': 1.2}
    )
    plt.title("Habits by Category", fontsize=16, fontweight='bold')
    plt.axis("equal")
    plt.show()


# ---- Line Chart with gradient effect and markers ----
def show_productivity_trend(habits):
    date_counts = {}

    for habit in habits:
        for date in habit.get("log", []):
            date_counts[date] = date_counts.get(date, 0) + 1

    if not date_counts:
        print("No completed habit data.")
        return

    dates = sorted(date_counts.keys(), key=lambda d: datetime.strptime(d, "%Y-%m-%d"))
    counts = [date_counts[d] for d in dates]
    date_objects = [datetime.strptime(d, "%Y-%m-%d") for d in dates]

    plt.figure(figsize=(9, 5))
    plt.plot(
        date_objects,
        counts,
        marker='o',
        markersize=8,
        color='#1f77b4',
        linewidth=3,
        linestyle='-',
    )
    plt.fill_between(date_objects, counts, color='#aec7e8', alpha=0.3)  # Gradient fill
    plt.xticks(rotation=45)
    plt.xlabel("Date", fontsize=12, fontweight='bold')
    plt.ylabel("Habits Completed", fontsize=12, fontweight='bold')
    plt.title("Productivity Trend", fontsize=16, fontweight='bold')
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()
