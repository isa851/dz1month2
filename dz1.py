# class Book:
#     def __init__(self, title, author, year):
#         self.title = title
#         self.author = author
#         self.year = year
#     def info(self):
#         return f"Название: {self.title}, Автор: {self.author}, Год: {self.year}"
# book = Book("Атомные привычки. ", "Джеймс Клир", 2018)
# print(book.info())



# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#     def area(self):
#         return self.width * self.height
#     def perimeter(self):
#         return 2 * (self.width + self.height)
#     def info(self):
#         return f"Ширина: {self.width}, Высота: {self.height}, Площадь: {self.area()}, Периметр: {self.perimeter()}"
# rectangle = Rectangle(4,6)
# print(rectangle.info())


# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# class Teacher(Person):
#     def __init__(self, name, age, subject):
#         super().__init__(name, age)
#         self.subject = subject
#     def info(self):
#         return f"Имя: {self.name}, Возраст: {self.age}, Предмет: {self.subject}"

# teacher = Teacher("Айжан", 35, "Математика")
# print(teacher.info())
