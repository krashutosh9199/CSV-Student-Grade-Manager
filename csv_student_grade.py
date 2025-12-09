import csv

# Custom Exception
class InvalidMarksError(Exception):
    pass


# Student Class
class Student:
    def __init__(self, sid, name, m1, m2, m3):
        self.sid = sid
        self.name = name
        self.m1 = float(m1)
        self.m2 = float(m2)
        self.m3 = float(m3)
        self.total = 0
        self.percent = 0
        self.grade = ""

    def calculate(self):
        if not (0 <= self.m1 <= 100 and 0 <= self.m2 <= 100 and 0 <= self.m3 <= 100):
            raise InvalidMarksError("Marks must be between 0 and 100")
        self.total = self.m1 + self.m2 + self.m3
        self.percent = self.total / 3
        if self.percent >= 90: self.grade = "A+"
        elif self.percent >= 80: self.grade = "A"
        elif self.percent >= 70: self.grade = "B"
        elif self.percent >= 60: self.grade = "C"
        elif self.percent >= 50: self.grade = "D"
        else: self.grade = "F"


# Main Program
students = []

# Read input CSV
with open("students_input.csv", "r") as f:
    reader = csv.reader(f)
    next(reader)  # skip header
    for row in reader:
        s = Student(row[0], row[1], row[2], row[3], row[4])
        s.calculate()
        students.append(s)

# Save output CSV
with open("students_output.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Name", "Total", "Percentage", "Grade"])
    for s in students:
        writer.writerow([s.sid, s.name, s.total, round(s.percent, 2), s.grade])

# Display output
print("\nStudent Grade Report:\n")
for s in students:
    print(f"{s.sid}  {s.name:10}  Total={s.total}  %={s.percent:.2f}  Grade={s.grade}")
