# Code Critique — Student Attendance and Warning System

## 1. Introduction

GitHub Copilot was used to generate a Python module that processes student attendance records from a CSV file, calculates absences, and assigns warning levels according to predefined business rules.

The generated code was reviewed and tested using synthetic attendance data to evaluate its correctness, reliability, and ability to handle edge cases.

## 2. What Copilot Got Right

- **Code organization:** Copilot divided the program into separate functions, making the code readable and maintainable.
- **CSV processing:** It correctly used Python's built-in `csv` library without requiring external dependencies.
- **Warning classification:** It correctly assigned Normal, First Warning, and Second Warning based on the number of absences.
- **Duplicate handling:** It used a set to prevent identical absence records from being counted multiple times.
- **Zero absences:** Students with no absences were included in the final report.
- **Error handling:** It handled missing files, missing columns, invalid attendance statuses, and empty files.
- **Documentation:** It included descriptive function names and docstrings.

Testing with synthetic attendance records confirmed that the main absence-counting and warning-classification logic worked correctly.

## 3. What Copilot Got Wrong

### Problem 1: Incorrect Handling of Equivalent Session Numbers

The generated code treated session numbers as strings:

`session = (row.get("session") or "").strip()`

This caused equivalent session numbers, such as `1` and `01`, to be treated as different sessions.

**Test Input:**

| Student ID | Session | Status |
|---|---|---|
| S001 | 1 | Absent |
| S001 | 01 | Absent |

- Expected result: 1 absence — Normal.
- Actual result: 2 absences — First Warning.

This logical error could result in an incorrect attendance warning.

### Problem 2: Conflicting Attendance Records

The generated code counted absence records using the following statement:

`absence_sessions.add((student_id, session))`

However, it did not check whether the same student was already recorded as present during the same session.

**Test Input:**

| Student ID | Session | Status |
|---|---|---|
| S001 | 1 | Present |
| S001 | 1 | Absent |
| S001 | 2 | Absent |

- Actual result: 2 absences — First Warning.
- Desired behavior: Display an error indicating conflicting attendance records.

The original specification did not explicitly define conflict resolution. Copilot implicitly prioritized absence records without documenting this assumption.

### Problem 3: Invalid Session Numbers

The generated code checked whether the session field was empty but did not verify whether it contained a valid session number.

For example, a session value of `abc` was accepted and counted as a valid session.

This revealed a limitation in input validation.

## 4. What Had to Be Changed

The following improvements were introduced after reviewing and testing the generated code:

1. Converted session numbers from strings to integers using `int(session)` to ensure consistent session identification.
2. Added validation to ensure that session numbers are positive integers.
3. Introduced a dictionary named `seen_sessions` to track attendance statuses for each student and session.
4. Added conflict detection to prevent inconsistent attendance records from producing misleading warnings.
5. Added descriptive error messages for invalid session numbers and conflicting records.

The original warning classification and absence-counting logic were retained because they worked correctly.

## 5. Testing and Validation

| Test Case | Original Logic | Modified Logic |
|---|---|---|
| Normal attendance records | Pass | Pass |
| Zero absences | Pass | Pass |
| Identical duplicate records | Pass | Pass |
| Equivalent session numbers | Fail | Pass |
| Conflicting attendance records | Not handled | Detected |
| Invalid session numbers | Fail | Pass |

Testing the modified logic confirmed that the identified problems were addressed without affecting the original absence-counting behavior.

## 6. Conclusion

GitHub Copilot successfully generated a well-structured and functional initial implementation, reducing the effort required to develop the module.

However, the generated code contained logical errors and undocumented assumptions that could produce incorrect results when processing unusual or inconsistent input data.

This assignment demonstrates the importance of reviewing, testing, and validating AI-generated code before using it in real-world applications. GitHub Copilot is a useful development assistant, but human supervision and software testing remain essential for ensuring correctness and reliability.