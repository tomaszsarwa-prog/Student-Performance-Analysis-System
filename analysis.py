# Module 7 - Data Analysis and Visualisation

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# CSV file location
FILE_NAME = Path(__file__).parent / "students.csv"
# Function to load student data
def load_data():

    try:
        df = pd.read_csv(FILE_NAME)
                # Validate subject marks and average marks
        numeric_columns = [
            "Python Programming",
            "Web Design",
            "Artificial Intelligence",
            "Creative Tools",
            "Mathematics",
            "Average Mark"
        ]

        for column in numeric_columns:
            df[column] = pd.to_numeric(df[column], errors="raise")

            if df[column].isna().any():
                raise ValueError(f"Missing marks in {column}")

            if not df[column].between(0, 100).all():
                raise ValueError(f"Invalid mark range in {column}")

        print("Student data loaded successfully.")
        print(f"Total Students: {len(df)}")

        return df

    except (OSError, ValueError) as error:
        print(f"Error loading data: {error}")
        return None
    # Function to analyse subject performance
def analyse_subjects(df):

    subjects = [
        "Python Programming",
        "Web Design",
        "Artificial Intelligence",
        "Creative Tools",
        "Mathematics"
    ]

    subject_averages = df[subjects].mean()

    print("\nSUBJECT PERFORMANCE - PANDAS")
    print("=" * 50)

    print(subject_averages.round(2))
    
   # Chart 1 - Pass vs Fail
def plot_pass_fail(df):

    results = df["Final Result"].value_counts()

    plt.figure(figsize=(8, 6))

    plt.pie(
        results.values,
        labels=results.index,
        autopct="%1.1f%%",
        colors=["green", "red"],
        startangle=90
    )

    plt.title("Student Performance - Pass vs Fail")
    plt.tight_layout()
    plt.savefig(FILE_NAME.parent / "chart_01_pass_fail.png", dpi=300)
    plt.show()
   # Chart 2 - Average Marks by Subject
def plot_subject_averages(df):

    subjects = [
        "Python Programming",
        "Web Design",
        "Artificial Intelligence",
        "Creative Tools",
        "Mathematics"
    ]

    averages = df[subjects].mean()

    plt.figure(figsize=(10, 6))

    bars = plt.bar(subjects, averages, color="steelblue")
    plt.bar_label(bars, fmt="%.2f%%", padding=3)

    plt.title("Average Marks by Subject")
    plt.xlabel("Subjects")
    plt.ylabel("Average Mark (%)")
    plt.ylim(0, 100)
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()

    plt.savefig(
        FILE_NAME.parent / "chart_02_subject_averages.png",
        dpi=300
    )

    plt.show()
   # Chart 3 - Student Performance
def plot_student_performance(df):

    names = df["Student Name"]
    averages = df["Average Mark"]

    colors = [
        "green" if mark >= 50 else "red"
        for mark in averages
    ]

    plt.figure(figsize=(14, 7))

    plt.bar(names, averages, color=colors)

    plt.axhline(
        y=50,
        color="black",
        linestyle="--",
        label="Pass Threshold (50%)"
    )

    plt.title("Individual Student Performance")
    plt.xlabel("Student Name")
    plt.ylabel("Average Mark (%)")
    plt.ylim(0, 100)
    plt.xticks(rotation=45, ha="right")
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        FILE_NAME.parent / "chart_03_student_performance.png",
        dpi=300
    )

    plt.show()
   # Chart 4 - Marks Distribution
def plot_marks_distribution(df):

    averages = df["Average Mark"]

    plt.figure(figsize=(10, 6))

    plt.hist(
        averages,
        bins=range(0, 101, 10),
        color="steelblue",
        edgecolor="black"
    )

    plt.title("Distribution of Student Average Marks")
    plt.xlabel("Average Mark (%)")
    plt.ylabel("Number of Students")
    plt.xticks(range(0, 101, 10))
    plt.xlim(0, 100)
    plt.tight_layout()

    plt.savefig(
        FILE_NAME.parent / "chart_04_marks_distribution.png",
        dpi=300
    )

    plt.show()
   # Chart 5 - Student Performance Heatmap
def plot_performance_heatmap(df):

    subjects = [
        "Python Programming",
        "Web Design",
        "Artificial Intelligence",
        "Creative Tools",
        "Mathematics"
    ]

    scores = df[subjects].to_numpy()
    names = df["Student Name"]

    plt.figure(figsize=(12, 10))

    plt.imshow(
        scores,
        cmap="RdYlGn",
        aspect="auto",
        vmin=0,
        vmax=100
    )

    plt.colorbar(label="Mark (%)")

    plt.xticks(
        range(len(subjects)),
        subjects,
        rotation=25,
        ha="right"
    )

    plt.yticks(range(len(names)), names)

    for i in range(len(names)):
        for j in range(len(subjects)):
            plt.text(
                j, i, f"{scores[i, j]:.0f}",
                ha="center",
                va="center",
                color="black"
            )

    plt.title("Student Performance Heatmap")
    plt.xlabel("Subjects")
    plt.ylabel("Students")
    plt.tight_layout()

    plt.savefig(
        FILE_NAME.parent / "chart_05_performance_heatmap.png",
        dpi=300
    )

    plt.show()
    
    # Test the analysis module independently
# Function to calculate statistical results
def calculate_statistics(df):

    averages = df["Average Mark"].to_numpy()

    print("\nSTATISTICAL ANALYSIS - NUMPY")
    print("=" * 50)

    print(f"Mean: {np.mean(averages):.2f}%")
    print(f"Median: {np.median(averages):.2f}%")
    print(f"Highest Average: {np.max(averages):.2f}%")
    print(f"Lowest Average: {np.min(averages):.2f}%")
    print(f"Standard Deviation: {np.std(averages):.2f}")

if __name__ == "__main__":

    df = load_data()

    if df is not None:
        print("\nFIRST FIVE STUDENT RECORDS")
        print("=" * 50)
        print(df.head())

        print("\nDATASET DIMENSIONS")
        print(df.shape)
        calculate_statistics(df)
        analyse_subjects(df)
        plot_pass_fail(df)
        plot_subject_averages(df)
        plot_student_performance(df)
        plot_marks_distribution(df)
        plot_performance_heatmap(df)
