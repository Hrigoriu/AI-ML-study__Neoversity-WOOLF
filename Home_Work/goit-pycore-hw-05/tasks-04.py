def input_error(func):
    """
    Створимо декоратор для обробки помилок введення користувача.
    """

    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            # Виникає, коли 'args' не вдається розпакувати 
            # (наприклад, 'add Bob' замість 'add Bob 123')
            return "Give me name and phone please."
        except KeyError:
            # Виникає, коли ім'я (ключ) не знайдено у словнику контактів
            return "Contact not found."
        except IndexError:
            # Виникає, коли 'args' порожній, але функція очікує 
            # аргументи (наприклад, 'phone' без імені)
            return "Enter user name."

    return inner


def parse_input(user_input):
    """
    Створимо функцію для який розбирає введений рядок на команду та аргументи.
    """
    # 'cmd' - перше слово (команда), 'args' - список інших слів (аргументи)
    cmd, *args = user_input.split()
    return cmd.lower(), args


@input_error
def add_contact(args, contacts):
    """
    Створимо функцію яка додає новий контакт у словник.
    Очікує 'args' у вигляді (name, phone).
    Викликає ValueError, якщо 'args' містить не 2 елементи.
    """
    name, phone = args  # Розпакування аргументів
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts):
    """
    Створимо функцію яка змінює номер існуючого контакту.
    Очікує 'args' у вигляді (name, phone).
    Викликає ValueError, якщо 'args' містить не 2 елементи.
    Викликає KeyError, якщо 'name' не знайдено.
    """
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact changed."
    else:
        raise KeyError


@input_error
def show_phone(args, contacts):
    """
    Створимо функцію яка показує номер телефону для вказаного контакту.
    Очікує 'args' у вигляді (name,).
    Викликає IndexError, якщо 'args' порожній.
    Викликає KeyError, якщо 'name' не знайдено.
    """
    name = args[0]  # Викличе IndexError, якщо args порожній
    return contacts[name]  # Викличе KeyError, якщо name_not_in contacts


@input_error
def show_all(args, contacts):
    """
    Створимо функцію яка показує всі збережені контакти.
    (Ця функція зазвичай не викликає помилок, але декоратор додано для уніфікації).   
    """
    if not contacts:
        return "No contacts found."
    
    # Форматуємо вивід
    result = ""
    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"
    return result.strip()  # .strip() для видалення останнього '\n'


def main():
    """
    Головна функція бота.
    """
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        try:
            user_input = input("Enter a command: ")
            if not user_input.strip():  # Обробка порожнього введення
                continue
                
            command, args = parse_input(user_input)

            if command in ["close", "exit"]:
                print("Good bye!")
                break
            elif command == "hello":
                print("How can I help you?")
            elif command == "add":
                print(add_contact(args, contacts))
            elif command == "change":
                print(change_contact(args, contacts))
            elif command == "phone":
                print(show_phone(args, contacts))
            elif command == "all":
                print(show_all(args, contacts))
            else:
                print("Invalid command.")
        
        except Exception as e:
            # Обробка інших неочікуваних помилок (наприклад, 'parse_input' 
            # на порожньому рядку, хоча ми додали 'strip')
            print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
