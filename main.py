print("Welcome to the Course Score Calculator!")

course1_score = float(input("Enter the score for Course 1: "))
course2_score = float(input("Enter the score for Course 2: "))
course3_score = float(input("Enter the score for Course 3: "))

if (
    course1_score < 0 or course1_score > 100
    or course2_score < 0 or course2_score > 100
    or course3_score < 0 or course3_score > 100
):
    print("Error: All scores must be between 0 and 100.")
else:
    total_score = course1_score + course2_score + course3_score
    average_score = total_score / 3

    if course1_score >= 80:
        course1_grade = "A"
    elif course1_score >= 70:
        course1_grade = "B"
    elif course1_score >= 60:
        course1_grade = "C"
    elif course1_score >= 50:
        course1_grade = "D"
    else:
        course1_grade = "F"

    if course1_score >= 50:
        course1_result = "Pass"
    else:
        course1_result = "Fail"

    if course2_score >= 80:
        course2_grade = "A"
    elif course2_score >= 70:
        course2_grade = "B"
    elif course2_score >= 60:
        course2_grade = "C"
    elif course2_score >= 50:
        course2_grade = "D"
    else:
        course2_grade = "F"

    if course2_score >= 50:
        course2_result = "Pass"
    else:
        course2_result = "Fail"

    if course3_score >= 80:
        course3_grade = "A"
    elif course3_score >= 70:
        course3_grade = "B"
    elif course3_score >= 60:
        course3_grade = "C"
    elif course3_score >= 50:
        course3_grade = "D"
    else:
        course3_grade = "F"

    if course3_score >= 50:
        course3_result = "Pass"
    else:
        course3_result = "Fail"

    if (
        course1_result == "Pass"
        and course2_result == "Pass"
        and course3_result == "Pass"
    ):
        overall_result = "Pass"
    else:
        overall_result = "Fail"

    print("Course 1 grade:", course1_grade)
    print("Course 1 result:", course1_result)

    print("Course 2 grade:", course2_grade)
    print("Course 2 result:", course2_result)

    print("Course 3 grade:", course3_grade)
    print("Course 3 result:", course3_result)

    print("Average score:", average_score)
    print("Overall result:", overall_result)
