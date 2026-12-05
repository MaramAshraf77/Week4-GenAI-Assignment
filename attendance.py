"""Summarize student absences and assign warning levels."""

import csv
from pathlib import Path


EXPECTED_COLUMNS = {"student_id", "session", "status"}


def read_attendance(csv_path):
    """Read and validate attendance records from a CSV file."""
    records = []

    with open(csv_path, newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        if reader.fieldnames is None:
            return records

        missing_columns = EXPECTED_COLUMNS.difference(reader.fieldnames)
        if missing_columns:
            missing = ", ".join(sorted(missing_columns))
            raise ValueError("CSV is missing required column(s): " + missing)

        for line_number, row in enumerate(reader, start=2):
            student_id = (row.get("student_id") or "").strip()
            session = (row.get("session") or "").strip()
            status = (row.get("status") or "").strip().lower()

            if status not in {"present", "absent"}:
                raise ValueError(
                    "Invalid attendance status on line "
                    + str(line_number)
                    + ": "
                    + repr(row.get("status"))
                    + ". Expected Present or Absent."
                )
            if not student_id or not session:
                raise ValueError(
                    "Student ID and session are required on line "
                    + str(line_number)
                    + "."
                )

            records.append((student_id, session, status))

    return records


def count_absences(records):
    """Return each student's absence count, counting each session once."""
    absence_sessions = set()
    student_ids = {}

    for student_id, session, status in records:
        student_ids.setdefault(student_id, None)
        if status == "absent":
            absence_sessions.add((student_id, session))

    counts = {student_id: 0 for student_id in student_ids}
    for student_id, _session in absence_sessions:
        counts[student_id] += 1
    return counts


def warning_level(absence_count):
    """Return the warning label for an absence count."""
    if absence_count <= 1:
        return "Normal"
    if absence_count <= 3:
        return "First Warning"
    return "Second Warning"


def print_report(absence_counts):
    """Print a formatted summary for all students."""
    print("{:<12} {:<18} {}".format("Student ID", "Absences", "Warning Level"))
    print("-" * 52)
    for student_id, total in absence_counts.items():
        print("{:<12} {:<18} {}".format(
            student_id, total, warning_level(total)
        ))


def main():
    """Load the default attendance file and display its summary."""
    csv_path = Path(__file__).with_name("attendance.csv")
    try:
        records = read_attendance(csv_path)
        if not records:
            print("No attendance records found.")
            return
        print_report(count_absences(records))
    except (OSError, csv.Error, ValueError) as error:
        print("Error: " + str(error))


if __name__ == "__main__":
    main()