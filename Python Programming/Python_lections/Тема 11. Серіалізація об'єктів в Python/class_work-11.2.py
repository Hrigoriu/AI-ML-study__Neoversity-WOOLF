#==============================================================================
        #! Серіалізація об'єктів Python за допомогою JSON (JavaScript Object Notation)
#==============================================================================
# JSON (JavaScript Object Notation) - це легкий формат обміну даними, який легко читається людьми та машинами. Він використовується для серіалізації та десеріалізації об'єктів у багатьох мовах програмування, включаючи Python. У Python модуль `json` дозволяє перетворювати Python-об'єкти у формат JSON та навпаки.
#===============================================================================
"""
{
  "name": "Gupalo Vasyl",
  "age": 30,
  "isStudent": true
}
"""

#==============================================================================
import json

some_data = {
    "key": "value",
    2: [1, 2, 3],
    "my_tuple": (5, 6),
    "my_dict": {"key": "value"},
}

json_string = json.dumps(some_data)
print(json_string)
unpacked_some_data = json.loads(json_string)
print(unpacked_some_data)

"""
{"key": "value", "2": [1, 2, 3], "my_tuple": [5, 6], "my_dict": {"key": "value"}}
{'key': 'value', '2': [1, 2, 3], 'my_tuple': [5, 6], 'my_dict': {'key': 'value'}}
"""

#==============================================================================
import json

# Python-об'єкт (словник)
data = {"name": "Gupalo Vasyl", "age": 30, "isStudent": True}

# Серіалізація у файл
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f)

#{"name": "Gupalo Vasyl", "age": 30, "isStudent": true}

#==============================================================================
import json

# Десеріалізація з файлу
with open("data.json", "r", encoding="utf-8") as f:
    data_from_file = json.load(f)
    print(data_from_file)

#{'name': 'Gupalo Vasyl', 'age': 30, 'isStudent': True}

#==============================================================================
import json

# Python-об'єкт (словник)
data = {"name": "Гупало Василь", "age": 30, "isStudent": True}

# Серіалізація у файл
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f)

"""
{
  "name": "\\u0413\\u0443\\u043f\\u0430\\u043b\\u043e \\u0412\\u0430\\u0441\\u0438\\u043b\\u044c",
  "age": 30,
  "isStudent": true
}
"""

#==============================================================================
import json

# Python-об'єкт (словник)
data = {"name": "Гупало Василь", "age": 30, "isStudent": True}

# Серіалізація у файл
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)

"""
  {
    "name": "Гупало Василь",
    "age": 30,
    "isStudent": true
}
"""

#==============================================================================