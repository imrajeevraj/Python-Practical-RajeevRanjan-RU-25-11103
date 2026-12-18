# Name: Rajeev Ranjan
# ERP: RU- 25 - 11103
# Course: B.Tech CSE (AI & ML in Association with IBM)
# Section: 3A
# Unit: 5
# Question: 5.2

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent
subjects = ["English", "Maths", "Physics", "Computing", "Chemistry"]
rng = np.random.default_rng(17)
baseline = np.linspace(31, 93, 25)[:, None]
marks = baseline + rng.normal(0, 7, (25, 5)) + [3, -2, -4, 8, 0]
students = pd.DataFrame(marks.round().clip(0, 100).astype(int), columns=subjects)
students.index = range(1, 26)
students.index.name = "Student_ID"
averages = students.mean()
students["Total"] = students.sum(axis=1)
students["Percentage"] = students["Total"] / len(subjects)
students["Grade"] = pd.cut(students["Percentage"], [0, 40, 50, 65, 80, 101],
                           labels=list("FDCBA"), right=False)
students.to_csv(folder / "students.csv")

colors = ["#14546b", "#168479", "#4265a8", "#bd6819", "#ae405b"]
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "axes.titleweight": "bold", "axes.titlepad": 16,
                     "axes.titlecolor": "#17364e", "font.size": 11})


def save(fig, ax, title, filename):
    ax.set_title(title)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.23)
    fig.tight_layout()
    fig.savefig(folder / filename, dpi=300)
    plt.close(fig)


fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, averages, color=colors, width=0.65)
ax.bar_label(bars, fmt="%.1f", label_type="center", color="white", weight="bold")
ax.axhline(averages.mean(), color="#202632", linestyle="--", label=f"Overall average {averages.mean():.1f}/100")
ax.legend(loc="upper left")
ax.set(ylim=(0, 100), ylabel="Average marks out of 100")
save(fig, ax, "Average marks by subject", "subject_averages.png")

counts = students["Grade"].value_counts().reindex(list("ABCDF"))
fig, ax = plt.subplots(figsize=(8, 5))
wedges, _, _ = ax.pie(counts, colors=colors, autopct="%.0f%%", startangle=90,
                      explode=[0.09, 0, 0, 0, 0], textprops={"color": "white"},
                      wedgeprops={"edgecolor": "white"})
ax.legend(wedges, [f"{g} ({n})" for g, n in counts.items()],
          title="Grade (students)", loc="center left", bbox_to_anchor=(1, 0.5))
save(fig, ax, "Grade distribution for 25 students", "grades.png")

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(students["Percentage"], bins=range(0, 101, 10), color=colors[0],
        edgecolor="white", label="Students")
ax.set(xlabel="Overall score (%)", ylabel="Number of students", xticks=range(0, 101, 10))
ax.yaxis.get_major_locator().set_params(integer=True)
ax.legend(loc="upper left")
save(fig, ax, "Distribution of overall scores", "percentages.png")
