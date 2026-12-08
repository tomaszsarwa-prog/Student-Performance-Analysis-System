
# Module 1 - Student Information

# List of student names
student_names = [
    "John Smith",
    "Emma Wilson",
    "James Brown",
    "Olivia Taylor",
    "Daniel Jones",
    "Sophia Davis",
    "William Clark",
    "Isabella Lewis",
    "Benjamin Walker",
    "Mia Hall",
    "Lucas Allen",
    "Charlotte Young",
    "Henry King",
    "Amelia Wright",
    "Alexander Scott",
    "Harper Green",
    "Michael Adams",
    "Evelyn Baker",
    "Thomas Nelson",
    "Emily Carter"
]

# Create an empty list for student records
students = []

# Create student records
for i in range(len(student_names)):
    student = {
        "student_id": 101 + i,
        "student_name": student_names[i],
        "course": "BCA Creative Computing",
        "email": f"student{101 + i}@example.com"
    }

    students.append(student)


# Function to display student details
def display_student():
    for student in students:
        print(f"Student Name: {student['student_name']}")
        print(f"Student ID: {student['student_id']}")
        print(f"Course: {student['course']}")
        print(f"Email: {student['email']}")
        print("-" * 40)

    print(f"Total Students: {len(students)}")


# Test this module independently
if __name__ == "__main__":
    display_student()
