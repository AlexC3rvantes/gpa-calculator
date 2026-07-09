"""
Weighted GPA Calculator
------------------------
Calculates GPA from a list of letter grades, with bonus points
for AP and Honors classes.
"""

# Maps each letter grade to its base GPA points
grade_points = {
    "A": 4.0,
    "B": 3.0,
    "C": 2.0,
    "D": 1.0,
    "F": 0.0
}


def calculate_weighted_gpa(grades, class_types):
    """
    grades: list of letter grades, e.g. ["A", "B", "A"]
    class_types: list of "Regular", "Honors", or "AP", same length as grades
    Returns the weighted GPA as a number.
    """
    total = 0
    for i in range(len(grades)):
        points = grade_points[grades[i]]

        if class_types[i] == "AP":
            points = points + 1.0
        elif class_types[i] == "Honors":
            points = points + 0.5
        # "Regular" gets no bonus, so no elif needed for it

        total = total + points

    return total / len(grades)


def get_class_input():
    """
    Asks the user, one class at a time, for a grade and class type.
    Returns two matching lists: grades and class_types.
    """
    grades = []
    class_types = []

    num_classes = int(input("How many classes? "))

    for i in range(num_classes):
        print(f"\nClass {i + 1}:")

        grade = input("  Letter grade (A/B/C/D/F): ").strip().upper()
        while grade not in grade_points:
            grade = input("  Invalid. Enter A, B, C, D, or F: ").strip().upper()

        valid_types = {"regular": "Regular", "honors": "Honors", "ap": "AP"}
        class_type = valid_types.get(input("  Type (Regular/Honors/AP): ").strip().lower())
        while class_type is None:
            class_type = valid_types.get(input("  Invalid. Enter Regular, Honors, or AP: ").strip().lower())

        grades.append(grade)
        class_types.append(class_type)

    return grades, class_types


def main():
    print("=== Weighted GPA Calculator ===\n")
    grades, class_types = get_class_input()
    gpa = calculate_weighted_gpa(grades, class_types)
    print(f"\nYour weighted GPA is: {gpa:.2f}")


if __name__ == "__main__":
    main()