class MarksManager:
    def __init__(self):
        self.records = {}
    def add_student(self, name, marks):
        self.records[name] = marks
    def average(self, name):
        marks = self.records[name]
        return sum(marks) / len(marks)
    def grade(self, name):
        avg = self.average(name)
        if avg >= 90:
            return "O"
        elif avg >= 80:
            return "E"
        elif avg >= 70:
            return "A"
        elif avg >= 60:
            return "B"
        elif avg >= 50:
            return "C"
        elif avg >= 40:
            return "D"
        return "F"
    def topper(self):
        if not self.records:
            return None
        return max(self.records, key=self.average)
    def save(self, filename="marks.txt"):
        with open(filename, "w") as f:
            for name in self.records:
                f.write(f"{name}: {self.average(name):.2f}\n")
manager = MarksManager()
while True:
    print("\n1. Add student  2. Show average  3. Show topper  4. Save  5. Exit")
    choice = input("Choose: ").strip()
    try:
        if choice == "1":
            name = input("Name: ").strip().title()
            text = input("Marks (space separated): ")
            marks = [float(m) for m in text.split()]
            if not name or not marks or not all(0 <= m <= 100 for m in marks):
                print("Enter a name and marks between 0 and 100.")
                continue
            manager.add_student(name, marks)
            print("Added!")
        elif choice == "2":
            name = input("Name: ").strip().title()
            print(f"Average: {manager.average(name):.2f}")
            print("Grade:", manager.grade(name))
        elif choice == "3":
            print("Topper:", manager.topper() or "No students yet")
        elif choice == "4":
            manager.save()
            print("Saved to marks.txt")
        elif choice == "5":
            break
        else:
            print("Choose 1 to 5.")
    except ValueError:
        print("Marks must be numbers.")
    except KeyError:
        print("Student not found.")
    except OSError:
        print("Could not save the file.")
