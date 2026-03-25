class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True

    def borrow(self):
        if self.is_available:
            self.is_available = False
            print("Книга взята")
        else:
            print("Книга уже выдана")

    def return_book(self):
        self.is_available = True
        print("Книга возвращена")

    def get_info(self):
        status = "Да" if self.is_available else "Нет"
        return f"{self.title}, {self.author}, {self.year} г. Доступна: {status}"


# Проверка
book1 = Book("Война и мир", "Толстой", 1867)
book2 = Book("Преступление и наказание", "Достоевский", 1866)

print(book1.get_info())
book1.borrow()
print(book1.get_info())
book1.borrow()  # Ошибка
book1.return_book()
print(book1.get_info())
book1.borrow()
print(book1.get_info())

print("\n" + "=" * 50 + "\n")


# Задача 2

class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        self.grades.append(grade)

    def average_grade(self):
        if self.grades:
            return sum(self.grades) / len(self.grades)
        return 0


class Group:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def show_top(self):
        best = max(self.students, key=lambda s: s.average_grade())
        print(f"Лучший студент: {best.name} (средний балл: {best.average_grade():.2f})")


# Проверка
# Создаём студентов
s1 = Student("Иван")
s2 = Student("Мария")
s3 = Student("Алексей")

# Добавляем оценки
s1.add_grade(5)
s1.add_grade(4)
s1.add_grade(5)

s2.add_grade(5)
s2.add_grade(5)
s2.add_grade(4)

s3.add_grade(3)
s3.add_grade(4)
s3.add_grade(4)

# Создаём группу и добавляем студентов
group = Group("Python-2024")
group.add_student(s1)
group.add_student(s2)
group.add_student(s3)

# Выводим лучшего
group.show_top()