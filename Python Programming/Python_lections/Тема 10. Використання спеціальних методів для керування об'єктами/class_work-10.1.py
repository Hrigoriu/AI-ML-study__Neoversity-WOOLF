#==============================================================================
            #!метод __init__ - призначений для ініціалізації об'єкта класу!
#==============================================================================
class Human:
    def __init__(self, name: str, age: int = 0):
        self.name = name
        self.age = age

    def say_hello(self) -> str:
        return f'Hello! I am {self.name}'

bill = Human('Bill')
print(bill.say_hello())
print(bill.age)

jill = Human('Jill', 20)
print(jill.say_hello())
print(jill.age)

"""
Hello! I am Bill
0
Hello! I am Jill
20
"""
#==============================================================================

class Human:
    def __init__(self, name: str, age: int = 0):
        self.name = name
        self.age = age
        # Виклик методу під час ініціалізації
        self.is_adult = self.__check_adulthood()  
        
        # Приклад логування
        print(f"Створено Human: {self.name}, Вік: {self.age}, Дорослий: {self.is_adult}")

    def say_hello(self) -> str:
        return f'Hello! I am {self.name}'

    def __check_adulthood(self) -> bool:
        return self.age >= 18

bill = Human('Bill')
print(bill.say_hello())
print(f"Вік: {bill.age}, Дорослий: {bill.is_adult}")

jill = Human('Jill', 20)
print(jill.say_hello())
print(f"Вік: {jill.age}, Дорослий: {jill.is_adult}")

"""
Створено Human: Bill, Вік: 0, Дорослий: False
Hello! I am Bill
Вік: 0, Дорослий: False
Створено Human: Jill, Вік: 20, Дорослий: True
Hello! I am Jill
Вік: 20, Дорослий: True
"""
#==============================================================================
            #!Методи __rpr__ - призначений для надання офіційного текстового представлення об'єкта, яке можна використати для відтворення об'єкта!
#==============================================================================

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"

point = Point(2, 3)
print(repr(point))  
# Виводить: Point(x=2, y=3)
#==============================================================================

class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"

original_point = Point(2, 3)
print(repr(original_point))  

# Використання рядка, повернутого __repr__, для створення нового об'єкта
new_point = eval(repr(original_point))
print(new_point)
"""
Point(x=2, y=3)
Point(x=2, y=3)
"""
#==============================================================================

class Point:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Point(x={self.x}, y={self.y})"

original_point = Point(2, 3)
print(repr(original_point))  

# Використання рядка, повернутого __repr__, для створення нового об'єкта
new_point = eval(repr(original_point))
print(new_point)

"""
Point(x=2, y=3)
Point(x=2, y=3)
"""
#==============================================================================
            #!Методи __str__ - призначений для надання зручного текстового представлення об'єкта!
#==============================================================================

class Human:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Human named {self.name} who is {self.age} years old"
    
    def __repr__(self):
        return f"Human({self.name}, {self.age})"

human = Human("Alice", 30)
print(human)
print(repr(human))
# Human named Alice who is 30 years old
# Human(Alice, 30)
#==============================================================================
            #!Методи __getitem__ - призначений для отримання елементів об'єкта за індексом або ключем!
#==============================================================================
            #!Методи __setitem__ - призначений для встановлення значень елементів об'єкта за індексом або ключем!
#==============================================================================

class SimpleDict:
    def __init__(self):
        self.__data = {}

    def __getitem__(self, key):
        return self.__data.get(key, "Key not found")

    def __setitem__(self, key, value):
        self.__data[key] = value

# Використання класу
simple_dict = SimpleDict()
simple_dict['name'] = 'Boris'
print(simple_dict['name'])  
print(simple_dict['age'])  
"""
Boris
Key not found
"""
#==============================================================================

class BoundedList:
    def __init__(self, min_value: int, max_value: int):
        self.min_value = min_value
        self.max_value = max_value
        self.__data = []

    def __getitem__(self, index: int):
        return self.__data[index]

    def __setitem__(self, index: int, value: int):
        if not (self.min_value <= value <= self.max_value):
            raise ValueError(f"Value {value} must be between {self.min_value} and {self.max_value}")
        if index >= len(self.__data):
            # Додати новий елемент, якщо індекс виходить за межі
            self.__data.append(value)
        else:
            # Замінити існуючий елемент
            self.__data[index] = value

    def __repr__(self):
        return f"BoundedList({self.max_value}, {self.min_value})"

    def __str__(self):
        return str(self.__data)

if __name__ == '__main__':
    temperatures = BoundedList(18, 26)

    for i, el in enumerate([20, 22, 25, 27]):
        try:
            temperatures[i] = el
        except ValueError as e:
            print(e)

    print(temperatures)
"""
Value 27 must be between 18 and 26
[20, 22, 25]
"""
#==============================================================================

from collections import UserList

class BoundedList(UserList):
    def __init__(self, min_value: int, max_value: int, initial_list=None):
        super().__init__(initial_list if initial_list is not None else [])
        self.min_value = min_value
        self.max_value = max_value
        self.__validate_list()

    def __validate_list(self):
        for item in self.data:
            self.__validate_item(item)

    def __validate_item(self, item):
        if not (self.min_value <= item <= self.max_value):
            raise ValueError(f"Item {item} must be between {self.min_value} and {self.max_value}")

    def append(self, item):
        self.__validate_item(item)
        super().append(item)

    def insert(self, i, item):
        self.__validate_item(item)
        super().insert(i, item)

    def __setitem__(self, i, item):
        self.__validate_item(item)
        super().__setitem__(i, item)

    def __repr__(self):
        return f"BoundedList({self.max_value}, {self.min_value})"

    def __str__(self):
        return str(self.data)

if __name__ == '__main__':
    temperatures = BoundedList(18, 26, [19, 21, 22])
    print(temperatures)

    for el in [20, 22, 25, 27]:
        try:
            temperatures.append(el)
        except ValueError as e:
            print(e)

    print(temperatures)
"""
[19, 21, 22]
Item 27 must be between 18 and 26
[19, 21, 22, 20, 22, 25]
"""
#==============================================================================

def __getitem__(self, index):
        # Додати спеціальну логіку тут, наприклад, логування або перевірку
        print(f"Accessing item at index {index}")
        # Викликати оригінальний метод __getitem__
        return super().__getitem__(index)  

#==============================================================================

"""
Перевизначення математичних операторів:
__add__(self, other) для оператора +
__sub__(self, other) для оператора -
__mul__(self, other) для оператора *
__truediv__(self, other) для оператора /
__floordiv__(self, other) для оператора цілочисельного ділення //
__mod__(self, other) для оператора залишку від ділення %
__pow__(self, other) для оператора * піднесення до степеня
"""

#==============================================================================

from collections import UserDict

class MyDict(UserDict):
    def __add__(self, other):
        temp_dict = self.data.copy()
        temp_dict.update(other)
        return MyDict(temp_dict)

    def __sub__(self, other):
        temp_dict = self.data.copy()
        for key in other:
            if key in temp_dict:
                temp_dict.pop(key)
        return MyDict(temp_dict)

if __name__ == '__main__':
    d1 = MyDict({1: 'a', 2: 'b'})
    d2 = MyDict({3: 'c', 4: 'd'})

    d3 = d1 + d2
    print(d3)

    d4 = d3 - d2
    print(d4)

"""
{1: 'a', 2: 'b', 3: 'c', 4: 'd'}
{1: 'a', 2: 'b'}

"""
#==============================================================================

class ComplexNumber:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        return ComplexNumber(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other):
        return ComplexNumber(self.real - other.real, self.imag - other.imag)

    def __mul__(self, other):
        real_part = self.real * other.real - self.imag * other.imag
        imag_part = self.real * other.imag + self.imag * other.real
        return ComplexNumber(real_part, imag_part)

    def __str__(self):
        return f"{self.real} + {self.imag}i"

if __name__ == "__main__":
    num1 = ComplexNumber(1, 2)
    num2 = ComplexNumber(3, 4)
    print(f"Сума: {num1 + num2}")
    print(f"Різниця: {num1 - num2}")
    print(f"Добуток: {num1 * num2}")

"""
Сума: 4 + 6i
Різниця: -2 + -2i
Добуток: -5 + 10i

"""
#==============================================================================

"""
Перевизначення операцій порівняння
__eq__(self, other) — визначає поведінку під час перевірки на відповідність (==);
__ne__(self, other) — визначає поведінку під час перевірки на невідповідність (!=);
__lt__(self, other) — визначає поведінку під час перевірки на менше <;
__gt__(self, other) — визначає поведінку під час перевірки на більше >;
__le__(self, other) — визначає поведінку під час перевірки на менше-дорівнює <=;
__ge__(self, other) — визначає поведінку під час перевірки на більше-дорівнює >=.
"""

#==============================================================================

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def __eq__(self, other):
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.area() == other.area()

    def __ne__(self, other):
        return not self.__eq__(other)

    def __lt__(self, other):
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.area() < other.area()

    def __le__(self, other):
        return self.__lt__(other) or self.__eq__(other)

    def __gt__(self, other):
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.area() > other.area()

    def __ge__(self, other):
        return self.__gt__(other) or self.__eq__(other)

if __name__ == "__main__":
    rect1 = Rectangle(5, 10)
    rect2 = Rectangle(3, 20)
    rect3 = Rectangle(5, 10)
    print(f"Площа прямокутників: {rect1.area()}, {rect2.area()}, {rect3.area()}")
    print(rect1 == rect3)  # True: площі рівні
    print(rect1 != rect2)  # True: площі не рівні
    print(rect1 < rect2)  # True: площа rect1  менша, ніж у rect2
    print(rect1 <= rect3)  # True: площі рівні, тому rect1 <= rect3
    print(rect1 > rect2)  # False: площа rect1 менша, ніж у rect2
    print(rect1 >= rect3)  # True: площі рівні, тому rect1 >= rect3

"""
Площа прямокутників: 50, 60, 50
True
True
True
True
False
True
"""
#==============================================================================

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __ne__(self, other):
        return not self.__eq__(other)

    def __lt__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x < other.x and self.y < other.y

    def __gt__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x > other.x and self.y > other.y

    def __le__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x <= other.x and self.y <= other.y

    def __ge__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x >= other.x and self.y >= other.y

if __name__ == "__main__":
    print(Point(0, 0) == Point(0, 0))  # True
    print(Point(0, 0) != Point(0, 0))  # False
    print(Point(0, 0) < Point(1, 0))  # False
    print(Point(0, 0) > Point(0, 1))  # False
    print(Point(0, 2) >= Point(0, 1))  # True
    print(Point(0, 0) <= Point(0, 0))  # True

#==============================================================================
"""
    !Управління атрибутами та методами в класах
"""
#==============================================================================
"""
Гетери (від англ. get - отримувати) - це методи, які дозволяють отримати значення поля. 
"""
#==============================================================================
"""
Сетери (від англ. set - встановлювати) - це методи, які дозволяють встановити значення поля.
"""
#==============================================================================

class Person:
    def __init__(self, age):
        self.__age = age  # Пряме присвоєння значення атрибуту в конструкторі

    @property
    def age(self):
        return self.__age  # Геттер повертає значення приватного поля

    @age.setter
    def age(self, value):
        if value < 0:
            # Валідація вхідного значення
            raise ValueError("Вік не може бути від'ємним")  
        # Присвоєння валідного значення приватному полю
        self.__age = value  

if __name__ == "__main__":
    person = Person(10)
    print(person.age)
    person.age = -5

"""
10
Traceback (most recent call last):
  File "d:\IT school\Projects\Projects_Neoversity\AI-ML-study__Neoversity-WOOLF\test.py", line 22, in <module>
    person.age = -5
    ^^^^^^^^^^
  File "d:\IT school\Projects\Projects_Neoversity\AI-ML-study__Neoversity-WOOLF\test.py", line 15, in age
    raise ValueError("Вік не може бути від'ємним")
ValueError: Вік не може бути від'ємним
"""
#==============================================================================

class Person:
    def __init__(self, age):
        # Спочатку встановлюємо __age як None
        self.__age = None
        # Використовуємо сеттер для встановлення віку, що дозволяє валідацію вхідного значення
        self.age = age

    @property
    def age(self):
        # Геттер повертає значення приватного поля
        return self.__age

    @age.setter
    def age(self, value):
        if value < 0:
            # Валідація вхідного значення
            raise ValueError("Вік не може бути від'ємним")
        # Присвоєння валідного значення приватному полю
        self.__age = value

if __name__ == "__main__":
    person = Person(-10)
    print(person.age)

"""
Traceback (most recent call last):
  File "d:\IT school\Projects\Projects_Neoversity\AI-ML-study__Neoversity-WOOLF\test.py", line 24, in <module>
    person = Person(-10)
  File "d:\IT school\Projects\Projects_Neoversity\AI-ML-study__Neoversity-WOOLF\test.py", line 8, in __init__
    self.age = age
    ^^^^^^^^
  File "d:\IT school\Projects\Projects_Neoversity\AI-ML-study__Neoversity-WOOLF\test.py", line 19, in age
    raise ValueError("Вік не може бути від'ємним")
ValueError: Вік не може бути від'ємним
"""

#==============================================================================

class Person:
    def __init__(self, name: str, age: int, is_active: bool, is_admin: bool):
        self.name = name
        self.age = age
        self._is_active = None
        self.__is_admin = None
        self._is_active = is_active
        self.__is_admin = is_admin

    @property
    def is_active(self):
        return self._is_active

    @is_active.setter
    def is_active(self, value: bool):
        # Тут можна додати будь-яку логіку перевірки або обробки
        self._is_active = value

    @property
    def is_admin(self):
        return self.__is_admin

    @is_admin.setter
    def is_admin(self, value: bool):
        # Тут можна додати будь-яку логіку перевірки або обробки
        self.__is_admin = value

    def greeting(self):
        return f"Hi {self.name}"

if __name__ == "__main__":
    p = Person("Boris", 34, True, False)
    print(p.is_admin)  # Використовуємо геттер
    p.is_admin = True  # Використовуємо сеттер
    print(p.is_admin)

"""
False
True
"""

#==============================================================================

"""
    ! Статичні та класові методи
"""

#==============================================================================
    # @staticmethod - це декоратор, який використовується для визначення статичного методу в класі.
# Статичний метод не має доступу до екземпляра класу (self)
#==============================================================================

class Geometry:
    PI = 3.14159

    @staticmethod
    def area_of_circle(radius):
        return Geometry.PI * radius ** 2

print(Geometry.area_of_circle(5))  # 78.53975
#==============================================================================
    # @classmethod - це декоратор, який використовується для визначення класового методу в класі.
# Класовий метод отримує клас як перший аргумент (cls) замість екземпляра класу (self). 
# Він може отримувати доступ до атрибутів класу та викликати інші методи класу.
#==============================================================================

class Employee:
    def __init__(self, name, position):
        self.name = name
        self.position = position

    @classmethod
    def from_string(cls, employee_info):
        name, position = employee_info.split(',')
        return cls(name, position)

employee_info = "John Doe,Manager"
john_doe = Employee.from_string(employee_info)

print(john_doe.name)  # Виведе: John Doe
print(john_doe.position)  # Виведе: Manager
#==============================================================================
