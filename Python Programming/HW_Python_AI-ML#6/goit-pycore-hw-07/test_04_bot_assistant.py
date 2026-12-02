
"""
Тести для 04_bot_assistant.py

Запуск:
    poetry run python -m unittest -v test_04_bot_assistant.py
"""

import importlib.util
import tempfile
import unittest

from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch


# Імпортуємо файл, назва якого починається з цифри.
MODULE_PATH = Path(__file__).with_name("04_bot_assistant.py")

spec = importlib.util.spec_from_file_location(
    "bot_assistant",
    MODULE_PATH
)

bot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bot)


# ============================================================
# ТЕСТИ КЛАСУ NAME
# ============================================================

class TestName(unittest.TestCase):
    """Перевірка класу Name."""

    def test_valid_name(self):
        name = bot.Name("Григорій")
        self.assertEqual(name.value, "Григорій")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            bot.Name("")

    def test_name_with_spaces(self):
        name = bot.Name("Іван Петренко")
        self.assertEqual(name.value, "Іван Петренко")

    def test_name_with_extra_spaces(self):
        name = bot.Name("  Григорій  ")
        self.assertEqual(name.value, "Григорій")


# ============================================================
# ТЕСТИ КЛАСУ PHONE
# ============================================================

class TestPhone(unittest.TestCase):
    """Перевірка валідації телефонних номерів."""

    def test_valid_phone(self):
        phone = bot.Phone("0671234567")
        self.assertEqual(phone.value, "0671234567")

    def test_phone_too_short(self):
        with self.assertRaises(ValueError):
            bot.Phone("067123456")

    def test_phone_too_long(self):
        with self.assertRaises(ValueError):
            bot.Phone("06712345678")

    def test_phone_with_letters(self):
        with self.assertRaises(ValueError):
            bot.Phone("06712345ab")

    def test_phone_with_plus(self):
        with self.assertRaises(ValueError):
            bot.Phone("+380671234567")

    def test_phone_with_spaces(self):
        with self.assertRaises(ValueError):
            bot.Phone("067 123 4567")

    def test_empty_phone(self):
        with self.assertRaises(ValueError):
            bot.Phone("")


# ============================================================
# ТЕСТИ КЛАСУ BIRTHDAY
# ============================================================

class TestBirthday(unittest.TestCase):
    """Перевірка дати народження."""

    def test_valid_birthday(self):
        birthday = bot.Birthday("31.01.1984")

        self.assertEqual(
            birthday.value,
            date(1984, 1, 31)
        )

    def test_birthday_date_property(self):
        birthday = bot.Birthday("15.05.1990")

        self.assertEqual(
            birthday.date,
            date(1990, 5, 15)
        )

    def test_invalid_format_iso(self):
        with self.assertRaises(ValueError):
            bot.Birthday("1984-01-31")

    def test_invalid_format_slash(self):
        with self.assertRaises(ValueError):
            bot.Birthday("31/01/1984")

    def test_invalid_day(self):
        with self.assertRaises(ValueError):
            bot.Birthday("32.01.1984")

    def test_invalid_month(self):
        with self.assertRaises(ValueError):
            bot.Birthday("15.13.1984")

    def test_invalid_february_date(self):
        with self.assertRaises(ValueError):
            bot.Birthday("30.02.2024")

    def test_invalid_leap_year_date(self):
        with self.assertRaises(ValueError):
            bot.Birthday("29.02.2023")

    def test_valid_leap_year_date(self):
        birthday = bot.Birthday("29.02.2024")

        self.assertEqual(
            birthday.value,
            date(2024, 2, 29)
        )

    def test_empty_birthday(self):
        with self.assertRaises(ValueError):
            bot.Birthday("")


# ============================================================
# ТЕСТИ КЛАСУ RECORD
# ============================================================

class TestRecord(unittest.TestCase):
    """Перевірка роботи одного контакту."""

    def setUp(self):
        self.record = bot.Record("Григорій")

    def test_add_phone(self):
        self.record.add_phone("0671234567")

        self.assertEqual(
            len(self.record.phones),
            1
        )

    def test_find_phone(self):
        self.record.add_phone("0671234567")

        phone = self.record.find_phone("0671234567")

        self.assertIsNotNone(phone)
        self.assertEqual(phone.value, "0671234567")

    def test_find_nonexistent_phone(self):
        self.assertIsNone(
            self.record.find_phone("0671234567")
        )

    def test_add_duplicate_phone(self):
        self.record.add_phone("0671234567")

        with self.assertRaises(ValueError):
            self.record.add_phone("0671234567")

    def test_remove_phone(self):
        self.record.add_phone("0671234567")
        self.record.remove_phone("0671234567")

        self.assertEqual(len(self.record.phones), 0)

    def test_remove_nonexistent_phone(self):
        with self.assertRaises(ValueError):
            self.record.remove_phone("0671234567")

    def test_edit_phone(self):
        self.record.add_phone("0671234567")

        self.record.edit_phone(
            "0671234567",
            "0501234567"
        )

        self.assertIsNone(
            self.record.find_phone("0671234567")
        )

        self.assertIsNotNone(
            self.record.find_phone("0501234567")
        )

    def test_edit_phone_invalid_new_number(self):
        self.record.add_phone("0671234567")

        with self.assertRaises(ValueError):
            self.record.edit_phone(
                "0671234567",
                "123"
            )

        # Старий номер повинен залишитися.
        self.assertIsNotNone(
            self.record.find_phone("0671234567")
        )

    def test_edit_nonexistent_phone(self):
        with self.assertRaises(ValueError):
            self.record.edit_phone(
                "0671234567",
                "0501234567"
            )

    def test_add_birthday(self):
        self.record.add_birthday("31.01.1984")

        self.assertEqual(
            self.record.birthday.value,
            date(1984, 1, 31)
        )

    def test_add_invalid_birthday(self):
        with self.assertRaises(ValueError):
            self.record.add_birthday("31.02.1984")


# ============================================================
# ТЕСТИ КЛАСУ ADDRESSBOOK
# ============================================================

class TestAddressBook(unittest.TestCase):
    """Перевірка адресної книги."""

    def setUp(self):
        self.book = bot.AddressBook()

    def test_add_record(self):
        record = bot.Record("Григорій")
        self.book.add_record(record)

        self.assertIs(
            self.book.find("Григорій"),
            record
        )

    def test_find_nonexistent_record(self):
        self.assertIsNone(
            self.book.find("Невідомий")
        )

    def test_add_duplicate_record(self):
        self.book.add_record(bot.Record("Григорій"))

        with self.assertRaises(ValueError):
            self.book.add_record(bot.Record("Григорій"))

    def test_delete_record(self):
        self.book.add_record(bot.Record("Григорій"))
        self.book.delete("Григорій")

        self.assertIsNone(
            self.book.find("Григорій")
        )

    def test_delete_nonexistent_record(self):
        with self.assertRaises(KeyError):
            self.book.delete("Невідомий")

    def test_upcoming_birthdays_returns_list(self):
        result = self.book.get_upcoming_birthdays()

        self.assertIsInstance(result, list)

    def test_upcoming_birthday_is_included(self):
        tomorrow = date.today() + timedelta(days=1)
        birthday = tomorrow.strftime("%d.%m.%Y")

        record = bot.Record("Тест")
        record.add_birthday(birthday)
        self.book.add_record(record)

        result = self.book.get_upcoming_birthdays()

        self.assertTrue(
            any(item["name"] == "Тест" for item in result)
        )

    def test_birthday_outside_week_is_not_included(self):
        future = date.today() + timedelta(days=30)

        record = bot.Record("Далекий")
        record.add_birthday(future.strftime("%d.%m.%Y"))
        self.book.add_record(record)

        result = self.book.get_upcoming_birthdays()

        self.assertFalse(
            any(item["name"] == "Далекий" for item in result)
        )

    def test_upcoming_birthdays_result_structure(self):
        tomorrow = date.today() + timedelta(days=1)

        record = bot.Record("Тест")
        record.add_birthday(tomorrow.strftime("%d.%m.%Y"))
        self.book.add_record(record)

        result = self.book.get_upcoming_birthdays()

        if result:
            self.assertIn("name", result[0])
            self.assertIn("congratulation_date", result[0])

    def test_weekend_birthday_moves_to_monday(self):
        # Знаходимо найближчу суботу в межах наступних 7 днів.
        saturday = next(
            date.today() + timedelta(days=i)
            for i in range(7)
            if (date.today() + timedelta(days=i)).weekday() == 5
        )

        record = bot.Record("Суботній")
        record.add_birthday(saturday.strftime("%d.%m.%Y"))
        self.book.add_record(record)

        result = self.book.get_upcoming_birthdays()

        item = next(
            (item for item in result if item["name"] == "Суботній"),
            None
        )

        self.assertIsNotNone(item)

        expected_monday = saturday + timedelta(days=2)

        self.assertEqual(
            item["congratulation_date"],
            expected_monday.strftime("%d.%m.%Y")
        )

    def test_sunday_birthday_moves_to_monday(self):
        sunday = next(
            date.today() + timedelta(days=i)
            for i in range(7)
            if (date.today() + timedelta(days=i)).weekday() == 6
        )

        record = bot.Record("Недільний")
        record.add_birthday(sunday.strftime("%d.%m.%Y"))
        self.book.add_record(record)

        result = self.book.get_upcoming_birthdays()

        item = next(
            (item for item in result if item["name"] == "Недільний"),
            None
        )

        self.assertIsNotNone(item)

        expected_monday = sunday + timedelta(days=1)

        self.assertEqual(
            item["congratulation_date"],
            expected_monday.strftime("%d.%m.%Y")
        )


# ============================================================
# ТЕСТИ ЗБЕРЕЖЕННЯ ТА ЗАВАНТАЖЕННЯ JSON
# ============================================================

class TestPersistence(unittest.TestCase):
    """Перевірка збереження та завантаження JSON."""

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = Path(self.temp_dir.name) / "contacts.json"

        self.patch_file = patch.object(
            bot,
            "CONTACTS_FILE",
            self.file_path
        )
        self.patch_file.start()

    def tearDown(self):
        self.patch_file.stop()
        self.temp_dir.cleanup()

    def test_save_and_load_contact(self):
        book = bot.AddressBook()

        record = bot.Record("Григорій")
        record.add_phone("0671234567")
        record.add_birthday("31.01.1984")

        book.add_record(record)

        bot.save_contacts(book)
        loaded_book = bot.load_contacts()

        loaded_record = loaded_book.find("Григорій")

        self.assertIsNotNone(loaded_record)
        self.assertIsNotNone(
            loaded_record.find_phone("0671234567")
        )
        self.assertEqual(
            loaded_record.birthday.value,
            date(1984, 1, 31)
        )

    def test_load_nonexistent_file(self):
        book = bot.load_contacts()

        self.assertIsInstance(book, bot.AddressBook)
        self.assertEqual(len(book), 0)

    def test_save_empty_address_book(self):
        book = bot.AddressBook()

        bot.save_contacts(book)

        self.assertTrue(self.file_path.exists())

    def test_load_legacy_format(self):
        # Старий формат: ім'я контакту -> один телефон.
        self.file_path.write_text(
            '{"Григорій": "0671234567"}',
            encoding="utf-8"
        )

        book = bot.load_contacts()
        record = book.find("Григорій")

        self.assertIsNotNone(record)
        self.assertIsNotNone(
            record.find_phone("0671234567")
        )


# ============================================================
# ТЕСТИ ОБРОБНИКІВ КОМАНД
# ============================================================

class TestCommandHandlers(unittest.TestCase):
    """Перевірка обробників команд бота."""

    def setUp(self):
        self.book = bot.AddressBook()

    def get_output(self, function, args):
        """
        Отримує текст, який повертає обробник команди.

        Обробники повертають рядок через return.
        Друк цього рядка виконує головний цикл main().
        """

        return function(args, self.book)

    def test_add_contact(self):
        output = self.get_output(
            bot.add_contact,
            ["Григорій", "0671234567"]
        )

        record = self.book.find("Григорій")

        self.assertIsNotNone(record)
        self.assertIsNotNone(
            record.find_phone("0671234567")
        )
        self.assertIn("додано", output)

    def test_add_contact_missing_arguments(self):
        output = self.get_output(
            bot.add_contact,
            ["Григорій"]
        )

        self.assertTrue(output)
        self.assertIsNone(self.book.find("Григорій"))

    def test_add_contact_invalid_phone(self):
        output = self.get_output(
            bot.add_contact,
            ["Григорій", "123"]
        )

        self.assertTrue(output)
        self.assertIsNone(self.book.find("Григорій"))

    def test_change_contact(self):
        self.get_output(
            bot.add_contact,
            ["Григорій", "0671234567"]
        )

        output = self.get_output(
            bot.change_contact,
            ["Григорій", "0671234567", "0501234567"]
        )

        record = self.book.find("Григорій")

        self.assertIsNone(
            record.find_phone("0671234567")
        )

        self.assertIsNotNone(
            record.find_phone("0501234567")
        )
        self.assertIn("змінено", output)

    def test_show_phone(self):
        self.get_output(
            bot.add_contact,
            ["Григорій", "0671234567"]
        )

        output = self.get_output(
            bot.show_phone,
            ["Григорій"]
        )

        self.assertIn("0671234567", output)

    def test_show_all(self):
        self.get_output(
            bot.add_contact,
            ["Григорій", "0671234567"]
        )

        output = self.get_output(
            bot.show_all,
            []
        )

        self.assertIn("Григорій", output)

    def test_add_birthday_handler(self):
        self.get_output(
            bot.add_contact,
            ["Григорій", "0671234567"]
        )

        output = self.get_output(
            bot.add_birthday,
            ["Григорій", "31.01.1984"]
        )

        record = self.book.find("Григорій")

        self.assertEqual(
            record.birthday.value,
            date(1984, 1, 31)
        )
        self.assertTrue(output)

    def test_show_birthday_handler(self):
        self.get_output(
            bot.add_contact,
            ["Григорій", "0671234567"]
        )

        self.get_output(
            bot.add_birthday,
            ["Григорій", "31.01.1984"]
        )

        output = self.get_output(
            bot.show_birthday,
            ["Григорій"]
        )

        self.assertIn("31.01.1984", output)

    def test_birthdays_handler(self):
        output = self.get_output(
            bot.birthdays,
            []
        )

        self.assertIsInstance(output, str)

    def test_show_phone_unknown_contact(self):
        output = self.get_output(
            bot.show_phone,
            ["Невідомий"]
        )

        self.assertTrue(output)
        self.assertIn("Контакт не знайдено", output)

    def test_change_contact_missing_arguments(self):
        output = self.get_output(
            bot.change_contact,
            ["Григорій"]
        )

        self.assertTrue(output)


# ============================================================
# ЗАПУСК ТЕСТІВ
# ============================================================

if __name__ == "__main__":
    unittest.main(verbosity=2)
