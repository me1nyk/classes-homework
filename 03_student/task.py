class Student:
    """
    Represents a student with a name and a list of grades.

    Example:
    s = Student("Alex")
    s.add_grade(80)
    s.add_grade(90)
    s.add_grade(100)
    s.average_grade()  -> 90

    A student with no grades yet should return 0 from average_grade(),
    not raise an error.
    """

    def __init__(self, name):
        self.name = name
        self.grades = []


    def add_grade(self, grade):
        self.grades.append((grade))


    def average_grade(self):
       if len(self.grades) == 0:
            return 0

       total = 0
       for grade in self.grades:
            total += grade
       return total / len(self.grades)



s = Student("Alex")
s.add_grade(80)
s.add_grade(90)
s.add_grade(100)


print("Name:", s.name)

print("Grades:", s.grades)

print("Average grade:", s.average_grade())