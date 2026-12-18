import matplotlib.pyplot as plt

# Both lists have 5 items
students = ["Alice", "Bob", "Charlie", "David", "Eve"]
std_avg = [82, 76, 91, 85, 88]

# Create the bar chart
bars = plt.bar(
    students,
    std_avg,
    color=["blue", "green", "orange", "purple", "red"]
)

# Optional: add exact mark labels above each bar
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height}",
        ha="center",
        va="bottom"
    )

plt.title("Student wise average")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.ylim(0, 100)  # Optional: scale y-axis from 0 to 100
plt.show()