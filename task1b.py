class Student:
    def __init__(self, name):
        self.__name = name
        self.__grades = {} 

    def add_grade(self, subject, score):
        if 0 <= score <= 100:
            self.__grades[subject] = score
            print(f"Grade added: {subject} = {score}")
        else:
            print("Error: Score must be between 0 and 100.")

    def calculate_average(self):
        if len(self.__grades) == 0:
            return 0
        return sum(self.__grades.values()) / len(self.__grades)

    def get_info(self):
        print("\n=== Student Information ===")
        print(f"Name: {self.__name}")
        if self.__grades:
            print("Grades:")
            for subject, score in self.__grades.items():
                print(f"  {subject}: {score}")
            print(f"Average Score: {self.calculate_average():.2f}")
        else:
            print("No grades recorded yet.")

print("=== Student Grades Management System ===")
name = input("Enter student's name: ")
student = Student(name)

while True:
    print("\nOptions:")
    print("1. Add or update grade")
    print("2. Calculate average")
    print("3. View student info")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        subject = input("Enter subject name: ")
        try:
            score = float(input("Enter score (0–100): "))
            student.add_grade(subject, score)
        except ValueError:
            print("Invalid input. Please enter a number between 0 and 100.")

    elif choice == "2":
        avg = student.calculate_average()
        print(f"Current Average Score: {avg:.2f}")

    elif choice == "3":
        student.get_info()

    elif choice == "4":
        print("Exiting system. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")