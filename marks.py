# Student Marks Analyzer
# Beginner Python Project

marks = []

print("Enter marks of 5 subjects:")

for i in range(5):
    m = float(input(f"Subject {i+1}: "))
    marks.append(m)

total = sum(marks)
percentage = total / 5

print("\n------ Result ------")
print("Total Marks:", total)
print("Percentage:", percentage)

if percentage >= 75:
    print("Grade: Distinction")
elif percentage >= 60:
    print("Grade: First Class")
elif percentage >= 40:
    print("Grade: Pass")
else:
    print("Grade: Fail")
