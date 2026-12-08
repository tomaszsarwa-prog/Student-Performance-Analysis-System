
# Module 6 - Data Storage

import csv
from pathlib import Path
import student
import marks
import result


# CSV file location
FILE_NAME = Path(__file__).parent / "students.csv"

# Temporary file location
TEMP_FILE = FILE_NAME.with_suffix(".tmp")

# Temporary testing mode
SIMULATE_ERROR = False


# Function to save student records
def save_students():

    try:
        with open(TEMP_FILE, "w", newline="", encoding="utf-8") as file:

            writer = csv.writer(file)

            # Write column headers
            writer.writerow([
                "Student ID",
                "Student Name",
                "Course",
                "Email",
                *marks.subjects,
                "Total Marks",
                "Average Mark",
                "Highest Mark",
                "Lowest Mark",
                "Grade",
                "Final Result"
            ])

            # Save all student records
            for record in student.students:

                student_id = record["student_id"]
                scores = marks.get_marks(student_id)

                result.validate_marks(scores)

                total = result.calculate_total(scores)
                average = result.calculate_average(scores)
                highest = result.highest_mark(scores)
                lowest = result.lowest_mark(scores)
                grade = result.calculate_grade(average)
                final_result = result.calculate_result(scores)

                writer.writerow([
                    student_id,
                    record["student_name"],
                    record["course"],
                    record["email"],
                    *scores,
                    total,
                    round(average, 2),
                    highest,
                    lowest,
                    grade,
                    final_result
                ])

        # Simulate a saving error during testing
        if SIMULATE_ERROR:
            raise ValueError("Simulated saving error")

        # Replace the original CSV after successful saving
        TEMP_FILE.replace(FILE_NAME)

        print("Student records saved successfully.")
        print("File location:", FILE_NAME)

        return True

    except (OSError, ValueError, KeyError, csv.Error) as error:
        print(f"Error saving records: {error}")

        # Remove incomplete temporary file
        try:
            TEMP_FILE.unlink(missing_ok=True)
        except OSError as cleanup_error:
            print(f"Error removing temporary file: {cleanup_error}")

        return False


# Function to retrieve student records
def load_students():

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:

            reader = csv.DictReader(file)
            records = list(reader)

        print("Student records loaded successfully.")
        print("Total Records:", len(records))

        return records

    except (OSError, csv.Error) as error:
        print(f"Error loading records: {error}")
        return []


# Test this module independently
if __name__ == "__main__":

    if save_students():

        records = load_students()

        print("\nSAVED STUDENT RECORDS")
        print("=" * 50)

        for record in records:
            print(
                record["Student ID"],
                record["Student Name"],
                record["Average Mark"],
                record["Final Result"]
            )
