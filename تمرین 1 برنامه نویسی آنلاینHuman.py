class Human:

    counter = 0

    def __init__(self, name, age, height, weight):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight

        Human.counter += 1

    def die(self):
        Human.counter -= 1

    def Get_age(self):
        return self.age


class Student(Human):

    def __init__(self, name, age, height, weight, student_id):
        super().__init__(name, age, height, weight)

        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average(self):
        if len(self.grades) > 0:
            return sum(self.grades) / len(self.grades)
        else:
            return 0

    def show_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Height:", self.height)
        print("Weight:", self.weight)
        print("Student ID:", self.student_id)
        print("Grades:", self.grades)
        print("Average:", self.average())


student1 = Student("Abbas", 22, 173, 70, 1405)

student1.add_grade(18)
student1.add_grade(16)
student1.add_grade(20)

student1.show_info()

print("Number of Humans:", Human.counter)
