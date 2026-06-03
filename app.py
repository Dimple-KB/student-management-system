name = input("Enter your name: ")
age = int(input("Enter your age: "))
college_name = input("Enter your college name: ")
branch = input("Enter your branch: ")
subject_1 = int(input("Enter marks scored in Subject 1: "))
subject_2 = int(input("Enter marks scored in Subject 2: "))
subject_3 = int(input("Enter marks scored in Subject 3: "))
total_marks = subject_1 + subject_2 + subject_3
average = total_marks / 3
percentage = (total_marks/300) * 100
if percentage >= 35:
    result = "PASS"
else:
    result = "FAIL"
print("===STUDENT PROFILE===")
print("Name:", name)
print("Age:", age)
print("College Name:", college_name)
print("Branch:", branch)
print("Mark 1:", subject_1)
print("Mark 2:", subject_2)
print("Mark 3:", subject_3)
print("Total Marks:", total_marks)
print("Average:", average)
print("Percentage:", percentage, "%")
print("Result:", result)
