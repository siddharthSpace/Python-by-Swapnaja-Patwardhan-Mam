import numpy as np
import matplotlib.pyplot as plt

# Define your data first
subjects = ["Math", "Science", "English", "History"]
sub_avg = [85, 90, 78, 88]

# 1 Line graph - Subjectwise average
plt.plot(
    subjects,
    sub_avg,
    color="red",
    marker="o",
)
plt.show()