# Name: Rajeev Ranjan
# ERP: RU- 25 - 11103
# Course: B.Tech CSE (AI & ML in Association with IBM)
# Section: 3A
# Unit: 1
# Question: 1.3

def read_number(prompt, low, high=None):
    while True:
        try:
            value = int(input(prompt))
            if value >= low and (high is None or value <= high):
                return value
        except ValueError:
            pass
        print("Enter a whole number within the requested range.")


def read_student():
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(read_number(f"Subject {i} (0-100): ", 0, 100) for i in range(1, 5))
    return roll, name, marks


count = read_number("Number of students (at least 1): ", 1)
students = tuple(read_student() for _ in range(count))
results = []
totals = [0] * 4
passed = 0
print(f"{'Roll':<15} {'Name':<20} Total  Percent  Grade")
for roll, name, marks in students:
    for i, mark in enumerate(marks):
        totals[i] += mark
    total = sum(marks)
    percent = total / 4
    grade = "F"
    if min(marks) >= 40:
        passed += 1
        grade = "A" if percent >= 80 else "B" if percent >= 65 else "C" if percent >= 50 else "D"
    results.append((name, percent))
    print(f"{roll:<15} {name:<20} {total:>5}  {percent:>6.2f}%  {grade}")

results.sort(key=lambda row: row[1], reverse=True)
for label, score in [("Top", results[0][1]), ("Lowest", results[-1][1])]:
    print(f"{label} ({score:.2f}%):", ", ".join(n for n, p in results if p == score))
print("Subject averages:", ", ".join(f"{t / count:.2f}" for t in totals))
print("Passed all subjects:", passed)
print("Ranked names:", tuple(name for name, percent in results))
