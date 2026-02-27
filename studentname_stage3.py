
name = input("Enter student name: ")
mark1 = float(input("Enter marks for Subject 1 (0-100): "))
mark2 = float(input("Enter marks for Subject 2 (0-100): "))
mark3 = float(input("Enter marks for Subject 3 (0-100): "))


def calculate_grade(name, mark1, mark2, mark3):
    total = mark1 + mark2 + mark3
    percentage = (total / 300) * 100

    if percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
       grade = "F"
    print("\n" + name)
    print(f"Total: {total}/300")
    print(f"Percentage: {percentage:.1f}%")
    print("Grade:", grade)


calculate_grade(name, mark1, mark2, mark3)