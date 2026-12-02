#==============================================================================
        #!Серіалізація об'єктів у Python
#==============================================================================
"""
Серіалізація об'єктів у Python - це процес перетворення об'єктів Python у формат, який можна зберігати або передавати, наприклад, у вигляді байтів або тексту. Це дозволяє зберігати стан об'єктів і відновлювати їх пізніше.
"""
#==============================================================================
expenses = {"hotel": 150, "breakfast": 30, "taxi": 15, "lunch": 20}

file_name = "expenses.txt"
with open(file_name, "w") as fh:
    for key, value in expenses.items():
        fh.write(f"{key}|{value}\n")

"""
hotel|150
breakfast|30
taxi|15
lunch|20
"""

#==============================================================================
file_name = "expenses.txt"
expenses = {}

with open(file_name, "r") as fh:
    raw_expenses = fh.readlines()
    for line in raw_expenses:
        key, value = line.split("|")
        expenses[key] = int(value)

print(expenses)

"""
{'hotel': 150, 'breakfast': 30, 'taxi': 15, 'lunch': 20}
"""
#==============================================================================
        #!Серіалізація об'єктів Python за допомогою pickle
#==============================================================================
# Pickle - це модуль у Python, який дозволяє серіалізувати та десеріалізувати об'єкти Python у байтовий формат. Це зручно для збереження стану об'єктів або передачі їх між різними програмами.
#==============================================================================

import pickle

# Об'єкт для серіалізації
my_data = {"key": "value", "num": 42}

# Серіалізація об'єкта в байтовий рядок
serialized_data = pickle.dumps(my_data)
# Виведе байтовий рядок
print(serialized_data)  

# Десеріалізація об'єкта з байтового рядка
deserialized_data = pickle.loads(serialized_data)
# Виведе вихідний об'єкт Python
print(deserialized_data)

"""
b'\\x80\\x04\\x95\\x1b\\x00\\x00\\x00\\x00\\x00\\x00\\x00}\\x94(\\x8c\\x03key\\x94\\x8c\\x05value\\x94\\x8c\\x03num\\x94K*u.'
{'key': 'value', 'num': 42}
"""

#==============================================================================
import pickle

# Об'єкт для серіалізації
my_data = {"key": "value", "num": 100}

# Серіалізація об'єкта у файл
with open("data.pickle", "wb") as file:
    pickle.dump(my_data, file)

#==============================================================================
import pickle

# Десеріалізація об'єкта з файлу
with open('data.pickle', 'rb') as file:
    deserialized_data = pickle.load(file)

# Виведе вихідний об'єкт Python
print(deserialized_data)
#{'key': 'value', 'num': 100}

#==============================================================================
import pickle

class Human:
    def __init__(self, name):
        self.name = name

bob = Human("Bob")
with open("instance.pickle", "wb") as file:
    pickle.dump(bob, file)

#==============================================================================
import pickle

class Human:
    def __init__(self, name):
        self.name = name

with open("instance.pickle", "rb") as file:
    loaded_instance = pickle.load(file)

print(loaded_instance.name)
#Bob

#==============================================================================
import pickle

with open("instance.pickle", "rb") as file:
    loaded_instance = pickle.load(file)

print(loaded_instance.name)
"""
Traceback (most recent call last):
  File "E:\\WebDir\\Works\\Python\\python-help-solution\\core_course\\topic8\\ex_pickle\\ex06.py", line 4, in <module>
    loaded_instance = pickle.load(file)
AttributeError: Can't get attribute 'Human' on <module '__main__' from 'E:\\\\WebDir\\\\Works\\\\Python\\\\python-help-solution\\\\core_course\\\\topic8\\\\ex_pickle\\\\ex06.py'>

"""

#==============================================================================
# Збереження налаштувань
settings = {'theme': 'dark', 'language': 'ukrainian'}
with open('settings.pickle', 'wb') as f:
    pickle.dump(settings, f)

# Завантаження налаштувань
with open('settings.pickle', 'rb') as f:
    loaded_settings = pickle.load(f)

print(loaded_settings)
# {'theme': 'dark', 'language': 'ukrainian'}

#==============================================================================