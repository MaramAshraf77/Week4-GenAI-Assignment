# Student Attendance and Warning System

## 1. Objective

Develop a Python module that reads student attendance records from a CSV file, calculates the total number of absences for each student, and determines the appropriate warning level.

## 2. Input

A CSV file named `attendance.csv` containing the following columns:

- `student_id`: A unique student identifier.
- `session`: The session number.
- `status`: Present or Absent.

## 3. Business Rules

| Number of Absences | Warning Level |
|---|---|
| 0–1 | Normal |
| 2–3 | First Warning |
| 4 or more | Second Warning |

## 4. Output

The program displays a summary containing:

- Student ID
- Total number of absences
- Warning level

## 5. Edge Cases

- Duplicate attendance records for the same student and session must not increase the absence count.
- Students with zero absences must appear in the final report.
- Invalid attendance statuses must be handled with a clear error message.
- An empty CSV file should display an appropriate message.

## 6. Constraints

- Use Python and its built-in CSV library.
- Do not use external dependencies.
- Use synthetic student data only.