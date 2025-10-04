while True:
    course_count = int(input("How many courses are you taking?: "))
    if course_count <= 0:
        print("Number of courses must be greater than zero")
    else:
        break

letter_grade = []
credit_hours = []
accepted_grade = ("A", "B", "C", "D", "F")
accepted_credit_hours = (4,3,2,1)

for i in range(course_count):
    course_number = i + 1
    while True:
        grade = input(f"Enter the grade for course number {course_number}: ").strip().upper()
        
        if grade not in accepted_grade:
            print("Invalid grade. Please enter A, B, C, D, or F.")
            continue  # restart this loop to ask again
        
        while True:
            try:
                credits = int(input(f"Enter the credit hours for course {course_number}: "))
                # Make sure the entered number is positive
                if credits > 0:
                    credit_hours.append(credits)
                    break
                else:
                    print("Credit hours must be greater than zero.")
            except ValueError:
                print("Please enter a valid number for credit hours.")
            

        letter_grade.append(grade)
        break
        

grade_to_points = {
    "A": 4.0,
    "B": 3.0,
    "C": 2.0,
    "D": 1.0,
    "F": 0.0
}

# Initalize totals
total_quality_points = 0
total_credit_hours = 0

# loop through each course 
for i in range(course_count):
    grade_point = grade_to_points[letter_grade[i]]
    quality_points = grade_point * credit_hours[i]

    total_quality_points += quality_points
    total_credit_hours += credit_hours[i]

# Avoid division by zero (in case something went wrong)
if total_credit_hours > 0:
    gpa = total_quality_points / total_credit_hours
    print(f"\nYour GPA is: {round(gpa, 2)}")
else:
    print("Error: No valid credit hours entered.")