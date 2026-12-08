
# Module 5 - Student Marks

# List of five subjects
subjects = [
    "Python Programming",
    "Web Design",
    "Artificial Intelligence",
    "Creative Tools",
    "Mathematics"
]

# Student marks stored in a dictionary
# Student ID: [marks for five subjects]

student_marks = {
    101: [85, 72, 90, 78, 80],
    102: [75, 82, 65, 90, 78],
    103: [45, 55, 60, 50, 40],
    104: [92, 88, 95, 85, 90],
    105: [30, 35, 40, 25, 35],
    106: [68, 74, 72, 80, 65],
    107: [55, 60, 58, 65, 52],
    108: [88, 92, 85, 95, 87],
    109: [42, 38, 45, 48, 40],
    110: [78, 85, 82, 88, 75],
    111: [65, 70, 68, 72, 60],
    112: [95, 90, 92, 98, 94],
    113: [52, 58, 55, 60, 50],
    114: [72, 78, 80, 75, 70],
    115: [35, 42, 38, 45, 40],
    116: [82, 88, 85, 90, 78],
    117: [60, 65, 62, 68, 58],
    118: [48, 45, 42, 50, 38],
    119: [90, 85, 88, 92, 86],
    120: [70, 75, 78, 82, 68]
}


# 
# Function to retrieve student marks
def get_marks(student_id):
    if student_id not in student_marks:
        raise KeyError(f"Student ID {student_id} not found.")

    return student_marks[student_id]




# Test this module independently
if __name__ == "__main__":
    print("Subjects:", subjects)
    print("Total Students:", len(student_marks))

    for student_id, marks in student_marks.items():
        print(f"Student ID: {student_id} | Marks: {marks}")

    print("Total Marks Recorded:",
          sum(len(marks) for marks in student_marks.values()))

    # Test student ID exception handling
    print("\nTESTING STUDENT IDs")
    print("-" * 50)

    test_ids = [101, 120, 999]

    for student_id in test_ids:
        try:
            print(f"Student ID: {student_id}")
            print("Marks:", get_marks(student_id))

        except KeyError as error:
            print(f"Error: {error}")

        print("-" * 50)
