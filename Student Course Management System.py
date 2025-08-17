# creating classes and methods
# Best to return rather than print at the end of methods
class Students:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.grade = []

    def add_grade(self, grades):
        self.grade.append(grades)  # out of 100

    def get_average(self):
        if not self.grade:  # avoid 0 error
            return 0
        return sum(self.grade) / len(self.grade)

    def get_details(self):
        return f"{self.age} years old {self.name}'s average grade is = {self.get_average()}"


class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.students = [] # As objects from diff classes are passed you can use their methods like in line 35

    def add_student(self, student):
        self.students.append(student)

    def remove_student(self, student):
        self.students.remove(student)

    def show_students(self):
        print(f"The following are the students of the {self.course_name} class:")
        for student in self.students:
            print(f"- {student.name}, avg grade = {student.get_average()}")

    def get_course_average(self):
        if not self.students:  # avoiding 0 error
            return 0
        total = 0
        for student in self.students:
            total += student.get_average()
        return f"the average grade in {self.course_name} class is - {total/len(self.students): .2f}"


# creating objects:
# Now student1 can access all the methods inside the class
student1 = Students("Jovian", 16) #defining student 1 as obj
student1.add_grade(95)
student1.add_grade(75)
student1.get_details()

student2 = Students("Nian", 23) #defining student 2 obj
student2.add_grade(100)
student2.add_grade(65)

course1 = Course("English") #defining course as obj
course1.add_student(student1)
course1.add_student(student2)

course1.show_students()
course1.remove_student(student1)

print(course1.get_course_average())

