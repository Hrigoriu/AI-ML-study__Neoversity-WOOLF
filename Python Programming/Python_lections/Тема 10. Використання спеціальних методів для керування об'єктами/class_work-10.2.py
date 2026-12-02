"""
☝ Функтори — це об'єкти, які поводяться як функції в тому сенсі, 
                що їх можна викликати та передавати їм аргументи.
"""
#==============================================================================
class Multiplier:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, other):
        return self.factor * other

# Створення екземпляра функтора
double = Multiplier(2)
triple = Multiplier(3)

# Виклик функтора
print(double(5))  # Виведе: 10
print(triple(3))  # Виведе: 9

#==============================================================================
class Counter:
    def __init__(self):
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count += 1

counter = Counter()
counter()
counter()
print(f"Викликано {counter.count} разів")
#Викликано 2 разів

#==============================================================================
class SmartCalculator:
    def __init__(self, operation='add'):
        self.operation = operation

    def __call__(self, a, b):
        if self.operation == 'add':
            return a + b
        elif self.operation == 'subtract':
            return a - b
        else:
            raise ValueError("Невідома операція")

add = SmartCalculator('add')
print(add(5, 3))  # 8

subtract = SmartCalculator('subtract')
print(subtract(10, 7))  # 3

#==============================================================================
    #!Створення об'єкта ітератора / генератора
#==============================================================================
"""
Ітератор у Python — це об'єкт, який дозволяє нам послідовно перебирати елементи будь-якого об'єкта ітерації (наприклад, списку, кортежу, словника) без потреби використання індексів. 
Він реалізує методи __iter__() і __next__() та дозволяє перебирати елементи послідовності, не завантажуючи всю послідовність у пам'ять.
"""
#==============================================================================
"""
Ітератор - це об'єкт, який дозволяє користувачу перебирати всі елементи контейнера без потреби знати внутрішню структуру контейнера. 
Реалізується за допомогою методів __iter__() та __next__(). 
Метод __iter__() повертає об'єкт ітератора, а 
метод __next__() автоматично викликається циклом for або функцією next() для отримання наступного елемента контейнера. 
Щоб створити ітератор, потрібно визначити клас з цими двома методами.

Генератор - це функція, яка дозволяє декларативно створювати ітератор за допомогою ключового слова yield. 
Він автоматично реалізує методи __iter__() та __next__(), тому більше не потрібно їх явно визначати. 
Створення генератора - це просто написання функції, яка використовує yield для повернення наступного значення.
"""
#=============================================================================
class CountDown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current == 0:
            raise StopIteration
        self.current -= 1
        return self.current

if __name__ == '__main__':
    counter = CountDown(5)
    for count in counter:
        print(count)

"""
4
3
2
1
0
"""

#==============================================================================
    #!Генератор — це спрощений спосіб створення ітераторів. 
#==============================================================================
def count_down(start):
    current = start
    current -= 1
    while current >= 0:
        yield current
        current -= 1

# Використання генератора
for count in count_down(5):
    print(count)

"""
4
3
2
1
0
"""

#==============================================================================
from random import randint

class RandIterator:
    def __init__(self, start, end, quantity):
        self.start = start
        self.end = end
        self.quantity = quantity
        self.count = 0

    def __iter__(self):
        return self

    def __next__(self):
        self.count += 1
        if self.count > self.quantity:
            raise StopIteration
        else:
            return randint(self.start, self.end)

if __name__ == '__main__':
    my_random_list = RandIterator(1, 20, 5)

    for rn in my_random_list:
        print(rn, end=' ')

"""
15 7 12 3 18 або інші випадкові числа в межах від 1 до 20 /14 8 15 13 16/
"""

#==============================================================================
from random import randint

def rand_generator(start, end, quantity):
    count = 0
    while count < quantity:
        yield randint(start, end)
        count += 1

if __name__ == '__main__':
    for rn in rand_generator(1, 20, 5):
        print(rn, end=' ')

"""
12 3 19 7 15 або інші випадкові числа в межах від 1 до 20 /11 1 7 9 4/
"""

#==============================================================================
def my_generator():
    received = yield "Ready"
    yield f"Received: {received}"

gen = my_generator()
print(next(gen))  
print(gen.send("Hello"))  

"""
Ready
Received: Hello
"""

#==============================================================================
def my_generator():
    try:
        yield "Working"
    except GeneratorExit:
        print("Generator is being closed")

gen = my_generator()
print(next(gen))  # Отримуємо "Working"
gen.close()  # Викликаємо закриття генератора

"""
Working
Generator is being closed
"""

#==============================================================================
def square_numbers():
    try:
        while True:  # Безкінечний цикл для прийому чисел
            number = yield  # Отримання числа через send()
            square = number ** 2  # Піднесення до квадрата
            yield square  # Повернення результату
    except GeneratorExit:
        print("Generator closed")

# Створення і старт генератора
gen = square_numbers()

# Ініціалізація генератора
next(gen)  # Або gen.send(None), щоб стартувати

# Відправлення числа в генератор і отримання результату
result = gen.send(10)  # Повинно повернути 100
print(f"Square of 10: {result}")

# Перехід до наступного очікування
next(gen)

# Відправлення іншого числа
result = gen.send(5)  # Повинно повернути 25
print(f"Square of 5: {result}")

# Закриття генератора
gen.close()

"""
Square of 10: 100
Square of 5: 25
Generator closed
"""

#==============================================================================
def filter_lines(keyword):
    print(f"Looking for {keyword}")
    try:
        while True:  # Нескінченний цикл, де генератор чекає на вхідні дані
            line = yield  # Отримання рядка через send()
            if keyword in line:  # Перевірка на наявність ключового слова
                yield f"Line accepted: {line}"
            else:
                yield None
    except GeneratorExit:
        print("Generator closed")

if __name__ == "__main__":
    # Створення і старт генератора
    gen = filter_lines("hello")
    next(gen)  # Потрібно для старту генератора
    messages = ["this is a test", "hello world", "another hello world line", "hello again", "goodbye"]
    hello_messages = []
    # Відправлення даних у генератор
    for message in messages:
        result = gen.send(message)  # Відправляємо повідомлення в генератор
        if result:  # Додаємо результат тільки якщо він не None
            hello_messages.append(result)
        next(gen)  # Продовжуємо до наступного yield: інструкція line = yield

    # Закриття генератора
    gen.close()
    print(hello_messages)

"""
Looking for hello
Generator closed
['Line accepted: hello world', 'Line accepted: another hello world line', 'Line accepted: hello again']
"""

#==============================================================================
    #!Створення власних менеджерів контексту
#==============================================================================
class MyContextManager:
    def __enter__(self):
        # Ініціалізація ресурсу
        print("Enter the block")
        return self  # Може повертати об'єкт

    def __exit__(self, exc_type, exc_value, traceback):
    # Звільнення ресурсів
    # exc_type: тип виключення
    # exc_val: значення виключення
    # exc_tb: трасування стека виключення
        print("Exit the block")
        if exc_type:
            print(f"Error detected: {exc_value}")
        # Повернення False передає виключення далі, True - поглинає виключення.
        return False

# Використання власного менеджера контексту
with MyContextManager() as my_resource:
    print("Inside the block")
    raise Exception("Something went wrong")

"""
Enter the block
Inside the block
Exit the block
Error detected: Something went wrong
Traceback (most recent call last):
  File "E:\\WebDir\\Works\\Python\\python-help-solution\\core_course\\topic7\\ex16.py", line 19, in <module>
    raise Exception("Something went wrong")
Exception: Something went wrong
"""

#==============================================================================
from contextlib import contextmanager

@contextmanager
def my_context_manager():
    # Ініціалізація ресурсу
    print("Enter the block")
    try:
        yield  # Місце виконання блоку `with`
    except Exception as e:
        # Обробка виключень
        print(f"Error detected: {e}")
        # Можна ре-підняти виключення або вирішити його тут
        raise
    finally:
        # Звільнення ресурсу
        print("Exit the block")

# Використання
with my_context_manager():
    print("Inside the block")
    raise Exception("Something went wrong")

"""
Enter the block
Inside the block
Exit the block
Error detected: Something went wrong
"""

#==============================================================================
class FileManager:
    def __init__(self, filename, mode='w', encoding='utf-8'):
        self.file = None
        self.opened = False
        self.filename = filename
        self.mode = mode
        self.encoding = encoding

    def __enter__(self):
        self.file = open(self.filename, self.mode, encoding=self.encoding)
        self.opened = True
        print("Відкриваємо файл", self.filename)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Завершення блоку with")
        if self.opened:
            print("Закриваємо файл", self.filename)
            self.file.close()
        self.opened = False


if __name__ == '__main__':
    with FileManager('new_file.txt') as f:
        f.write('Hello world!\n')
        f.write('The end\n')
"""
Відкриваємо файл new_file.txt
Завершення блоку with
Закриваємо файл new_file.txt
"""

#==============================================================================
from contextlib import contextmanager


@contextmanager
def file_manager(filename, mode='w', encoding='utf-8'):
    print("Відкриваємо файл", filename)
    file = open(filename, mode, encoding=encoding)
    try:
        yield file
    finally:
        print("Закриваємо файл", filename)
        file.close()
        print("Завершення блоку with")


if __name__ == '__main__':
    with file_manager('new_file.txt') as f:
        f.write('Hello world!\n')
        f.write('The end\n')

#==============================================================================
from contextlib import contextmanager
from datetime import datetime


@contextmanager
def managed_resource(*args, **kwargs):
    log = ''
    timestamp = datetime.now().timestamp()
    msg = f'{timestamp:<20}|{args[0]:^15}| open \n'
    log += msg
    file_handler = open(*args, **kwargs)
    try:
        yield file_handler
    finally:
        diff = datetime.now().timestamp() - timestamp
        msg = f'{timestamp:<20}|{args[0]:^15}| closed {round(diff, 6):>15}s \n'
        log += msg
        file_handler.close()
        print(log)


with managed_resource('new_file.txt', 'r') as f:
    print(f.read())

"""
Hello world!
The end

1707565076.245372  | new_file.txt  | open
1707565076.245372  | new_file.txt  | closed      0.004001.
"""

#==============================================================================
