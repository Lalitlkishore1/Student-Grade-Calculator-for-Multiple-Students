# Function to calculate average marks
def calculate_average(total):
    return total / 3


# Function to calculate grade
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "Fail"


# Main program
num_students = int(input("Enter number of students: "))

for i in range(num_students):

    print("\nStudent", i + 1)

    name = input("Enter student name: ")

    m1 = int(input("Enter marks for Subject 1: "))
    m2 = int(input("Enter marks for Subject 2: "))
    m3 = int(input("Enter marks for Subject 3: "))

    total = calculate_total(m1, m2, m3)
    average = calculate_average(total)
    grade = calculate_grade(average)

    print("\nResult for", name)
    print("Total Marks:", total)
    print("Average:", average)
    print("Grade:", grade)
