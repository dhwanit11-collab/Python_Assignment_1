from functools import reduce
students = {
    "Aarav": (85, 78, 92, 88),
    "Diya": (72, 65, 80, 70),
    "Rohan": (35, 45, 50, 38),
    "Meera": (90, 95, 88, 96),
    "Kabir": (55, 60, 42, 48)
}
def get_total(marks):
    total = 0
    for mark in marks:
        total += mark
    return total


def get_grade(percentage):
    if percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "F"

def get_result(marks):
    total = get_total(marks)
    percentage = (total / 400) * 100
    grade = get_grade(percentage)
    return total, percentage, grade

print("STUDENT RESULTS")
print("------------------------------")

for name, marks in students.items():
    total, percentage, grade = get_result(marks)
    print(f"{name}: Total = {total}, Percentage = {percentage:.2f}%, Grade = {grade}")
student_name = "Rohan"
original_marks = students[student_name]

grace_marks = list(map(lambda x: min(x + 5, 100), original_marks))
low_marks = list(filter(lambda x: x < 40, original_marks))

print("\nMAP AND FILTER")
print("------------------------------")
print("Student:", student_name)
print("Original Marks:", original_marks)
print("Marks after grace marks:", grace_marks)
print("Original marks below 40:", low_marks)
totals = []

for marks in students.values():
    totals.append(get_total(marks))
highest_total = reduce(lambda a, b: a if a > b else b, totals)

print("\nCLASS TOPPER")
print("------------------------------")

for name, marks in students.items():
    if get_total(marks) == highest_total:
        print("Topper:", name)
        print("Highest Total:", highest_total)