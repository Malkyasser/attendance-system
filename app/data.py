import numpy as np
import csv
import os
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(__file__), "attendance.csv")

COLUMNS = ["student_id", "name", "photo", "timestamp", "status"]


def save_attendance(student_id, name, photo_filename):
    """Save a new attendance record to CSV."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    row = [student_id, name, photo_filename, timestamp, "present"]

    file_exists = os.path.exists(DATA_FILE)
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(COLUMNS)
        writer.writerow(row)


def get_all_attendance():
    """Read all attendance records and return as list of dicts."""
    if not os.path.exists(DATA_FILE):
        return []

    records = []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(row)
    return records


def generate_stats(records):
    """Use NumPy to compute attendance statistics."""
    if not records:
        return {
            "total": 0,
            "present": 0,
            "attendance_rate": 0.0,
        }

    # Convert to NumPy array for analysis
    statuses = np.array([r["status"] for r in records])
    names = np.array([r["name"] for r in records])

    total = len(statuses)
    present_count = int(np.sum(statuses == "present"))
    attendance_rate = round(float(present_count / total * 100), 1) if total > 0 else 0.0

    # Unique students
    unique_students = int(np.unique(names).size)

    return {
        "total": total,
        "present": present_count,
        "attendance_rate": attendance_rate,
        "unique_students": unique_students,
    }
