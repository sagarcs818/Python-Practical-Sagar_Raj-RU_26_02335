# Name: Sagar Raj
# Roll Number: RU-26-02335
# Unit: 5
# Question Number: 5.2 - Multi-Chart Student Performance Report

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Python", "Maths", "Physics", "English", "Chemistry"]

# ---- dataset (24 students, 5 subjects) ----
rng = np.random.default_rng(7)
marks = rng.integers(30, 100, size=(24, 5))
df = pd.DataFrame(marks, columns=SUBJECTS)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])

df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100


def grade(p):
    return "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


df["Grade"] = df["Percentage"].apply(grade)
df.to_csv(os.path.join(BASE, "students_data.csv"), index=False)

avg = df[SUBJECTS].mean()
print("Subject averages:\n", avg.round(2), "\n")
print("Grade distribution:\n", df["Grade"].value_counts(), "\n")

# ---- (a) Bar chart ----
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#3498db", "#e74c3c", "#2ecc71", "#f39c12", "#9b59b6"]
bars = ax.bar(avg.index, avg.values, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8,
            f"{b.get_height():.1f}", ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_chart.png"), dpi=300)
plt.close(fig)

# ---- (b) Pie chart ----
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]   # explode top slice
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(counts.values, labels=counts.index, explode=explode, autopct="%1.1f%%",
       shadow=True, startangle=90,
       colors=["#2ecc71", "#3498db", "#f1c40f", "#e67e22", "#e74c3c"][:len(counts)])
ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
ax.legend(counts.index, title="Grade", loc="upper right")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_chart.png"), dpi=300)
plt.close(fig)

# ---- (c) Histogram ----
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#1abc9c", edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "histogram.png"), dpi=300)
plt.close(fig)

print("Saved: bar_chart.png, pie_chart.png, histogram.png, students_data.csv")
