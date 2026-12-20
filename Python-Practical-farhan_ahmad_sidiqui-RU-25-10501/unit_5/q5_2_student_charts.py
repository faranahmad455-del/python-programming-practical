# Name: Farhan Ahmad Sidiqui
# Roll Number: RU-25-10501
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.2 - Multi-Chart Student Performance Report

import matplotlib
matplotlib.use("Agg")  # save to files without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]


def grade_for(pct):
    return "A" if pct >= 90 else "B" if pct >= 75 else "C" if pct >= 60 else "D" if pct >= 40 else "F"


def build_df():
    rng = np.random.default_rng(10501)
    df = pd.DataFrame(rng.integers(25, 100, size=(24, 5)), columns=SUBJECTS)
    df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100
    df["Grade"] = df["Percentage"].apply(grade_for)
    return df


def main():
    df = build_df()
    avg = df[SUBJECTS].mean()
    grades = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
    grades = grades[grades > 0]
    print(df.head(), "\n")
    print("Subject averages:\n", avg.round(2), "\n")
    print("Grade distribution:\n", grades)
    df.to_csv("student_scores.csv", index=False)

    # (a) Bar chart
    fig, ax = plt.subplots(figsize=(8, 5))
    colors = ["#2b6cb0", "#dd6b20", "#38a169", "#805ad5", "#d53f8c"]
    bars = ax.bar(avg.index, avg.values, color=colors, label="Average marks")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set_title("Average Marks per Subject")
    ax.set_xlabel("Subject")
    ax.set_ylabel("Average marks")
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig("bar_chart.png", dpi=300)
    plt.close(fig)

    # (b) Pie chart with exploded top slice
    fig, ax = plt.subplots(figsize=(7, 7))
    explode = [0.1 if v == grades.max() else 0 for v in grades]
    wedges, *_ = ax.pie(grades.values, labels=grades.index, autopct="%1.1f%%", explode=explode,
                        startangle=90, shadow=True)
    ax.legend(wedges, [f"Grade {g}" for g in grades.index], title="Grades", loc="lower right")
    ax.set_title("Grade Distribution")
    fig.tight_layout()
    fig.savefig("pie_chart.png", dpi=300)
    plt.close(fig)

    # (c) Histogram
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, color="#319795", edgecolor="black", label="Students")
    ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Percentage")
    ax.set_ylabel("Number of students")
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.legend()
    fig.tight_layout()
    fig.savefig("histogram.png", dpi=300)
    plt.close(fig)

    print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")


if __name__ == "__main__":
    main()
