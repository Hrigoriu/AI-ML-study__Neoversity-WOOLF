import json                     # json - для роботи з JSON-файлами
import re                       # re - для регулярних виразів
from functools import wraps     # functools - для збереження метаданих оригінальної функції
from pathlib import Path        # pathlib - для роботи з файлами і директоріями

from colorama import Fore, init # colorama - для кольорового виведення


# Ініціалізуємо colorama для автоматичного скидання кольору.
init(autoreset=True)


# Банер, який відображається під час запуску бота.
welcom_baner = """
 _____                _                 _    ______         _
/  __ \\              | |               | |   | ___ \\       | |
| /  \\/  ___   _ __  | |_   __ _   ___ | |_  | |_/ /  ___  | |_
| |     / _ \\ | '_ \\ | __| / _` | / __|| __| | ___ \\ / _ \\ | __|
| \\__/\\| (_) || | | || |_ | (_| || (__ | |_  | |_/ /| (_) || |_
 \\____/ \\___/ |_| |_| \\__| \\__,_| \\___| \\__| \\____/  \\___/  \\__|
"""


# Шлях до файлу, у якому зберігаються контакти.
CONTACTS_FILE = Path("contacts.json")


# Інструкція для користувача.
HELP_TEXT = """
Commands:

  hello
      Привітання бота.

  add <name> <phone>
      Додати новий контакт або оновити існуючий.
      Example: add John 0631234567

  change <name> <new_phone>
      Змінити номер телефону.
      Example: change John 0671234567

  phone <name>
      Показати номер телефону.
      Example: phone John

  all
      Показати всі контакти.

  help
      Показати список команд.

  close | exit
      Завершити роботу бота.
"""


def load_contacts(path: Path = CONTACTS_FILE) -> dict[str, str]:
    """
    Завантажує контакти з JSON-файлу.

    Якщо файл відсутній або містить некоректний JSON,
    повертає порожній словник.
    """
    try:
        with path.open("r", encoding="utf-8") as file:
            contacts = json.load(file)

            if not isinstance(contacts, dict):
                return {}

            return contacts

    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_contacts(contacts: dict[str, str],
                  path: Path = CONTACTS_FILE) -> None:
    """
    Зберігає контакти у JSON-файл.
    """
    with path.open("w", encoding="utf-8") as file:
        json.dump(contacts, file, ensure_ascii=False, indent=2)


def parse_input(user_input: str) -> tuple[str, list[str]]:
    """
    Розділяє введений рядок на команду та аргументи.
    """
    parts = user_input.split() # Розбиваємо рядок за пробілами на список слів.
    # Н-д,  ("add", ["John", "123456"])
    if not parts:
        return "", []

    command = parts[0].lower()
    args = parts[1:]

    return command, args


def normalize_phone(phone_number: str) -> str:
    """
    Нормалізує український номер телефону до формату +380XXXXXXXXX.
    """
    # Видаляємо всі символи, крім цифр.
    phone_number = re.sub(r"\D", "", phone_number)

    # Якщо номер уже містить код України 380.
    if phone_number.startswith("380"):
        return "+" + phone_number

    # Якщо номер починається з 0 або введений без коду країни.
    return "+38" + phone_number


def validate_contact(name: str, phone: str) -> bool:
    """
    Перевіряє коректність імені та номера телефону.
    """
    # Видаляємо всі символи, крім цифр, для перевірки довжини.
    digits = re.sub(r"\D", "", phone)

    return (
        bool(name.strip())
        and 9 <= len(digits) <= 15
    )


def find_contact_name(
    name: str,
    contacts: dict[str, str]
) -> str | None:
    """
    Знаходить ім'я контакту без урахування регістру.
    """
    for saved_name in contacts:
        # casefold() порівнює рядки без урахування регістру.
        if saved_name.casefold() == name.casefold():
            return saved_name

    return None


def input_error(func):
    """
    Декоратор для обробки помилок введення користувача.

    Перехоплює KeyError, ValueError та IndexError,
    повертаючи користувачеві відповідне повідомлення.
    """
    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except ValueError as error:
            message = error.args[0] if error.args else (
                "Give me name and phone please."
            )
            return f"{Fore.YELLOW}{message}"

        except KeyError as error:
            message = error.args[0] if error.args else (
                "Contact not found."
            )
            return f"{Fore.YELLOW}{message}"

        except IndexError as error:
            message = error.args[0] if error.args else (
                "Enter user name."
            )
            return f"{Fore.YELLOW}{message}"

    return inner


@input_error
def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    """
    Додає новий контакт або оновлює номер існуючого контакту.
    """
    if len(args) != 2:
        raise ValueError("Give me name and phone please.")

    name, phone = args

    # Перевіряємо коректність введених даних.
    if not validate_contact(name, phone):
        raise ValueError("Invalid contact information.")

    # Нормалізуємо номер телефону.
    phone = normalize_phone(phone)

    # Перевіряємо, чи існує контакт з таким ім'ям.
    existing_name = find_contact_name(name, contacts)

    if existing_name is not None:
        # Якщо контакт існує, оновлюємо його номер.
        contacts[existing_name] = phone
        save_contacts(contacts)
        return f"{Fore.GREEN}Contact updated."

    # Якщо контакту немає, додаємо новий.
    contacts[name] = phone
    save_contacts(contacts)

    return f"{Fore.GREEN}Contact added."


@input_error
def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    """
    Змінює номер телефону існуючого контакту.
    """
    if len(args) != 2:
        raise ValueError("Give me name and new phone please.")

    name, phone = args

    # Перевіряємо коректність введених даних.
    if not validate_contact(name, phone):
        raise ValueError("Invalid name or phone number.")

    # Шукаємо контакт без урахування регістру.
    existing_name = find_contact_name(name, contacts)

    if existing_name is None:
        raise KeyError("Contact not found.")

    # Нормалізуємо номер та оновлюємо контакт.
    contacts[existing_name] = normalize_phone(phone)
    save_contacts(contacts)

    return f"{Fore.GREEN}Contact updated."


@input_error
def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    """
    Повертає номер телефону за ім'ям контакту.
    """
    if len(args) != 1:
        raise IndexError("Enter user name.")

    name = args[0]

    # Шукаємо контакт без урахування регістру.
    existing_name = find_contact_name(name, contacts)

    if existing_name is None:
        raise KeyError("Contact not found.")

    return f"{Fore.GREEN}{contacts[existing_name]}"


@input_error
def show_all(args: list[str], contacts: dict[str, str]) -> str:
    """
    Повертає всі контакти у вигляді одного рядка.
    """
    if args:
        raise ValueError("The 'all' command does not accept arguments.")

    if not contacts:
        return f"{Fore.YELLOW}No contacts saved."

    # Формуємо рядок з усіх контактів.
    return f"{Fore.GREEN}" + "\n".join(
        f"{name}: {phone}" for name, phone in contacts.items()
    )


def main() -> None:
    """
    Керує циклом взаємодії з користувачем.
    """
    # Завантажуємо контакти з файлу.
    contacts = load_contacts()

    # Виводимо банер та привітання.
    print(f"{Fore.CYAN}{welcom_baner}")
    print(f"{Fore.CYAN}Welcome to the assistant bot!")
    print(
        f"Enter '{Fore.MAGENTA}help{Fore.RESET}' "
        "to see the list of commands."
    )

    while True:
        user_input = input("Enter a command: ").strip()

        # Ігноруємо порожнє введення.
        if not user_input:
            continue

        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print(f"{Fore.CYAN}Good bye!")
            break

        elif command == "hello" and not args:
            print(f"{Fore.GREEN}How can I help you?")

        elif command == "help" and not args:
            print(HELP_TEXT)

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(args, contacts))

        else:
            print(
                f"{Fore.YELLOW}Invalid command. "
                f"Enter '{Fore.MAGENTA}help{Fore.YELLOW}' for reference."
            )


if __name__ == "__main__":
    try:
        main()
    except OSError as error:
        print(f"{Fore.RED}File error: {error}")