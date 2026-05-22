class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer) and
                course in lecturer.courses_attached and
                course in self.courses_in_progress):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def _get_average(self):
        if not self.grades:
            return 0 # возвращаем 0, если оценок ещё нет
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self._get_average()
        in_progress = ', '.join(self.courses_in_progress)
        finished = ', '.join(self.finished_courses)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg:.1f}\n" # оставляем один знак после запятой
                f"Курсы в процессе изучения: {in_progress}\n"
                f"Завершенные курсы: {finished}") # используем круглые скобки для длинных строк

    def __lt__(self, other):
        if not isinstance(other, (Student, Lecturer)):
            return False
        return self._get_average() < other._get_average()

    def __eq__(self, other):
        if not isinstance(other, (Student, Lecturer)):
            return False
        return self._get_average() == other._get_average()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _get_average(self):
        if not self.grades:
            return 0
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self._get_average()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg:.1f}")

    def __lt__(self, other):
        if not isinstance(other, (Lecturer, Student)):
            return False
        return self._get_average() < other._get_average()

    def __eq__(self, other):
        if not isinstance(other, (Lecturer, Student)):
            return False
        return self._get_average() == other._get_average()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade): # Теперь это могут делать только Reviewer, убрал из Mentor
        if (isinstance(student, Student) and
                course in self.courses_attached and
                course in student.courses_in_progress):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


def average_student_grade(students_list, course_name): # подсчет средней оценки за домашние задания по всем студентам
    all_grades = []
    for student in students_list:
        if isinstance(student, Student) and course_name in student.grades:
            all_grades.extend(student.grades[course_name])
    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)


def average_lecturer_grade(lecturers_list, course_name): # подсчет средней оценки за лекции всех лекторов
    all_grades = []
    for lecturer in lecturers_list:
        if isinstance(lecturer, Lecturer) and course_name in lecturer.grades:
            all_grades.extend(lecturer.grades[course_name])
    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)

# Тестовый блок
# Создаём по два экземпляра каждого класса
l1 = Lecturer('Иван', 'Иванов')
l2 = Lecturer('Борис', 'Кузнецов')
r1 = Reviewer('Пётр', 'Петров')
r2 = Reviewer('Мария', 'Сидорова')
s1 = Student('Ольга', 'Алёхина', 'Ж')
s2 = Student('Борис', 'Дмитриев', 'М')
l1.grades = {'Python': [10, 10, 9, 9]}
s1.courses_in_progress = ['Python', 'Git']
s1.finished_courses = ['Введение в программирование']
s1.grades = {'Python': [10, 10], 'Git': [9, 10]}

# Проверяем задание №3
print(l1)
print(r1)
print(s1)

# Настраиваем курсы
s1.courses_in_progress = ['Python']
s2.courses_in_progress = ['Python']
l1.courses_attached = ['Python']
l2.courses_attached = ['Python']
r1.courses_attached = ['Python']
r2.courses_attached = ['Python']

# Вызываем все созданные методы
r1.rate_hw(s1, 'Python', 8)
r1.rate_hw(s2, 'Python', 8)
r2.rate_hw(s1, 'Python', 9)
r2.rate_hw(s2, 'Python', 10)

s1.rate_lecture(l1, 'Python', 10)
s1.rate_lecture(l2, 'Python', 9)
s2.rate_lecture(l1, 'Python', 10)
s2.rate_lecture(l2, 'Python', 9)

# Формируем списки для проверки функций
students_list = [s1, s2]
lecturers_list = [l1, l2]
course_name = 'Python'

# Проверяем работу внешних функций
avg_stud_hw = average_student_grade(students_list, course_name)
avg_lect_lectures = average_lecturer_grade(lecturers_list, course_name)

# Выводим средние оценки
print(f"Средняя оценка за ДЗ по всем студентам по курсу {course_name}: {avg_stud_hw:.1f}")
print(f"Средняя оценка за лекции всех лекторов по курсу {course_name}: {avg_lect_lectures:.1f}")