import matplotlib.pyplot as plt

# Define your data inside this .py file
subjects = ["Math", "Science", "English", "History"]
sub_avg = [85, 90, 78, 88]

# 1 Line graph - Subjectwise average
plt.plot(
    subjects,
    sub_avg,
    color="red",
    marker="o",
    linestyle="-",
    linewidth=1,
    markersize=8
)
plt.title("Subject wise average")
plt.xlabel("subjects")
plt.ylabel("Average marks")

plt.ylim(0, 100)
plt.grid(True)
plt.show()