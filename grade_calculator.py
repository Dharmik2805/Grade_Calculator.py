# ==================================================
# TASK 3: Conditional Statements & Logical Flow
# Student Grade Evaluation System
# ==================================================

try:
    # Accepting marks input from user
    score = int(input("Please enter obtained marks (0 to 100): "))

    # Validation of marks range
    if score < 0 or score > 100:
        print("Error: Marks must be between 0 and 100.")

    # Distinction category with nested condition
    elif score >= 90:
        if score >= 96:
            print("Final Grade: A+")
            print("Status: Outstanding performance")
        else:
            print("Final Grade: A")
            print("Status: Excellent work")

    # Very good performance
    elif score >= 70 and score < 90:
        print("Final Grade: B")
        print("Status: Very good performance")

    # Average performance
    elif score >= 55:
        print("Final Grade: C")
        print("Status: Satisfactory")

    # Below average but pass
    elif score >= 40:
        print("Final Grade: D")
        print("Status: Needs improvement")

    # Fail condition
    else:
        print("Final Grade: F")
        print("Status: Failed")

# Handling invalid (non-numeric) input
except ValueError:
    print("Input Error: Please enter numeric marks only.")