
# Module 4 - Main Program

# Import all required modules
import student
import college
import result
import marks
import storage


# Main function
def main():

    print("STUDENT PERFORMANCE ANALYSIS SYSTEM")
    print("=" * 50)

    college.display_college()
    print()

    # Counters for student results
    passed_students = 0
    failed_students = 0
    error_students = 0

    # Process all student records
    for record in student.students:

        student_id = record["student_id"]

        try:
            # Retrieve and validate student marks
            student_scores = marks.get_marks(student_id)
            result.validate_marks(student_scores)

            # Display student information
            print("=" * 50)
            print(f"Student Name: {record['student_name']}")
            print(f"Student ID: {student_id}")
            print(f"Course: {record['course']}")
            print(f"Email: {record['email']}")
            print()

            # Display subject marks
            for subject, score in zip(marks.subjects, student_scores):
                print(f"{subject}: {score}%")

            # Calculate student results
            total = result.calculate_total(student_scores)
            average = result.calculate_average(student_scores)
            highest = result.highest_mark(student_scores)
            lowest = result.lowest_mark(student_scores)
            grade = result.calculate_grade(average)
            final_result = result.calculate_result(student_scores)

            # Display calculated results
            print()
            print(f"Total Marks: {total}/500")
            print(f"Average Mark: {average:.2f}%")
            print(f"Highest Mark: {highest}")
            print(f"Lowest Mark: {lowest}")
            print(f"Grade: {grade}")
            print(f"Final Result: {final_result}")

            # Count passed and failed students
            if final_result == "Pass":
                passed_students += 1
            else:
                failed_students += 1

        # Handle missing student marks
        except KeyError as error:
            print(f"Student ID {student_id}: {error}")
            error_students += 1

        # Handle invalid student marks
        except ValueError as error:
            print(f"Student ID {student_id}: {error}")
            error_students += 1

    # Display final summary
    print("=" * 50)
    print("STUDENT PERFORMANCE SUMMARY")
    print("=" * 50)
    print(f"Total Students: {len(student.students)}")
    print(f"Total Subjects: {len(marks.subjects)}")
    print(f"Passed Students: {passed_students}")
    print(f"Failed Students: {failed_students}")
    print(f"Students with Errors: {error_students}")

    # Save and retrieve student records
    print()
    print("=" * 50)
    print("DATA STORAGE")
    print("=" * 50)

    if error_students == 0:
        if storage.save_students():
            storage.load_students()
        else:
            print("Data retrieval skipped due to saving error.")
    else:
        print("Data not saved due to invalid student records.")
# Run the main program
if __name__ == "__main__":
    main()
