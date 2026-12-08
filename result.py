
# Module 3 - Student Results

# Function to validate student marks
def validate_marks(marks):
    if len(marks) != 5:
        raise ValueError("Exactly five marks are required.")

    for mark in marks:
        if not isinstance(mark, (int, float)):
            raise ValueError("Marks must be numbers.")

        if not 0 <= mark <= 100:
            raise ValueError("Marks must be between 0 and 100.")


# Function to calculate the student's grade
def calculate_grade(mark):
    if mark >= 70:
        return "Distinction"
    elif mark >= 50:
        return "Pass"
    else:
        return "Fail"


# Function to calculate total marks
def calculate_total(marks):
    validate_marks(marks)
    return sum(marks)


# Function to calculate average marks
def calculate_average(marks):
    validate_marks(marks)
    return sum(marks) / len(marks)


# Function to find the highest mark
def highest_mark(marks):
    validate_marks(marks)
    return max(marks)


# Function to find the lowest mark
def lowest_mark(marks):
    validate_marks(marks)
    return min(marks)


# Function to calculate Pass or Fail
def calculate_result(marks):
    if calculate_average(marks) >= 50:
        return "Pass"
    else:
        return "Fail"


# Test this module independently
if __name__ == "__main__":

    test_cases = [
        [85, 72, 90, 78, 80],
        [85, 120, 90, 78, 80],
        [85, -10, 90, 78, 80],
        [85, "abc", 90, 78, 80],
        [],
        [85, 72, 90]
    ]

    for marks in test_cases:
        print("Testing marks:", marks)

        try:
            print("Total Marks:", calculate_total(marks))
            print(f"Average Mark: {calculate_average(marks):.2f}%")
            print("Highest Mark:", highest_mark(marks))
            print("Lowest Mark:", lowest_mark(marks))
            print("Grade:", calculate_grade(calculate_average(marks)))
            print("Final Result:", calculate_result(marks))

        except ValueError as error:
            print(f"Error: {error}")

        print("-" * 50)
