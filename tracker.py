import csv
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "study_log.csv")
DAY_NAMES = {
    1: "Mon",
    2: "Tue",
    3: "Wed",
    4: "Thu",
    5: "Fri",
    6: "Sat",
    7: "Sun",
}


class StudySession:
    def __init__(self, day: int, subject: str, minutes: int):
        if not (1 <= day <= 7):
            raise ValueError("Day must be a whole number from 1 (Monday) to 7 (Sunday).")
        cleaned_subject = subject.strip()
        if not cleaned_subject:
            raise ValueError("Subject cannot be empty.")
        if minutes <= 0:
            raise ValueError("Minutes studied must be a positive whole number.")
        self.day = int(day)
        self.subject = cleaned_subject
        self.minutes = int(minutes)

    def to_row(self) -> list:
        return [self.day, self.subject, self.minutes]


def ensure_csv_exists(csv_path: str = CSV_PATH) -> None:
    if not os.path.exists(csv_path):
        with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["day", "subject", "minutes"])


def add_session(day: int, subject: str, minutes: int, csv_path: str = CSV_PATH) -> StudySession:
    ensure_csv_exists(csv_path)
    session = StudySession(day=day, subject=subject, minutes=minutes)
    with open(csv_path, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(session.to_row())
    return session


def load_sessions_df(csv_path: str = CSV_PATH) -> pd.DataFrame:
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    df = pd.read_csv(csv_path)
    if df.empty:
        raise ValueError("study_log.csv has no saved study sessions.")
    df["day"] = df["day"].astype(int)
    df["subject"] = df["subject"].astype(str).str.strip()
    df["minutes"] = df["minutes"].astype(int)
    return df


def view_saved_sessions(csv_path: str = CSV_PATH) -> None:
    try:
        df = load_sessions_df(csv_path)
        print("\n--- Saved Study Sessions ---")
        for i, row in df.iterrows():
            day_label = DAY_NAMES.get(int(row["day"]), str(row["day"]))
            print(f"{i + 1}. Day {int(row['day'])} ({day_label}) | {row['subject']} | {int(row['minutes'])} mins")
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")


def show_summary(csv_path: str = CSV_PATH) -> None:
    try:
        df = load_sessions_df(csv_path)
        minutes_arr = df["minutes"].to_numpy()

        total_mins = int(np.sum(minutes_arr))
        avg_mins = float(np.mean(minutes_arr))
        longest_session = int(np.max(minutes_arr))

        by_subject = df.groupby("subject", as_index=True)["minutes"].sum().sort_values(ascending=False)
        by_day = df.groupby("day", as_index=True)["minutes"].sum().sort_index()

        print("\n--- Study Time Summary ---")
        print(f"Total Study Time: {total_mins} minutes")
        print(f"Average Minutes per Session: {avg_mins:.2f} minutes")
        print(f"Longest Session: {longest_session} minutes")

        print("\nTotal Minutes by Subject:")
        for subj, mins in by_subject.items():
            print(f"  {subj}: {int(mins)} mins")

        print("\nTotal Minutes by Day:")
        for d, mins in by_day.items():
            label = DAY_NAMES.get(int(d), str(d))
            print(f"  Day {int(d)} ({label}): {int(mins)} mins")
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")


def generate_charts(csv_path: str = CSV_PATH) -> None:
    try:
        df = load_sessions_df(csv_path)

        by_subject = (
            df.groupby("subject", as_index=False)["minutes"]
            .sum()
            .sort_values(by="minutes", ascending=False)
        )
        plt.figure(figsize=(8, 4.5))
        plt.bar(by_subject["subject"], by_subject["minutes"])
        plt.title("Total Study Minutes by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes")
        plt.grid(axis="y", linestyle="--", alpha=0.5)
        plt.tight_layout()
        subj_chart_path = os.path.join(BASE_DIR, "chart_by_subject.png")
        plt.savefig(subj_chart_path, dpi=150)
        plt.close()

        by_day = (
            df.groupby("day", as_index=False)["minutes"]
            .sum()
            .sort_values(by="day", ascending=True)
        )
        by_day["day_label"] = by_day["day"].map(lambda d: f"{int(d)} ({DAY_NAMES.get(int(d), d)})")

        plt.figure(figsize=(8, 4.5))
        plt.plot(by_day["day_label"], by_day["minutes"], marker="o", linewidth=2)
        plt.title("Total Study Minutes by Day of Week")
        plt.xlabel("Day (1=Mon to 7=Sun)")
        plt.ylabel("Total Minutes")
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.tight_layout()
        day_chart_path = os.path.join(BASE_DIR, "chart_by_day.png")
        plt.savefig(day_chart_path, dpi=150)
        plt.close()

        print("\nCharts saved: chart_by_subject.png and chart_by_day.png")
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")


def prompt_add_session() -> None:
    try:
        day = int(input("Enter day (1-7, 1=Mon): ").strip())
        subject = input("Enter subject: ").strip()
        minutes = int(input("Enter minutes studied (positive whole number): ").strip())
        saved = add_session(day, subject, minutes)
        print(f"Session saved: Day {saved.day}, {saved.subject}, {saved.minutes} mins")
    except ValueError as e:
        print(f"Invalid input: {e}")


def run_menu() -> None:
    while True:
        print("\n=== Weekly Study Time Tracker ===")
        print("1. Add Session")
        print("2. View Saved Sessions")
        print("3. Show Summary")
        print("4. Display / Generate Charts")
        print("5. Exit")

        choice = input("Select an option (1-5): ").strip()
        if choice == "1":
            prompt_add_session()
        elif choice == "2":
            view_saved_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            generate_charts()
        elif choice == "5":
            print("Exiting Weekly Study Time Tracker.")
            break
        else:
            print("Invalid option. Please choose 1-5.")


if __name__ == "__main__":
    run_menu()
