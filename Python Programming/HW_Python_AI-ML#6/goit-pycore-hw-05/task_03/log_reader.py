
import argparse
from collections import Counter
from pathlib import Path


# Створимо дозволені абревіатури для рівнів логування та порядок їх виведення.
LOG_LEVELS = ("INFO", "DEBUG", "ERROR", "WARNING")


def parse_log_line(line: str) -> dict[str, str]:
    """
    Розбирає один рядок лог-файлу на складові.

    Формат: YYYY-MM-DD HH:MM:SS LEVEL Message

    Повертає словник із датою, часом, рівнем та повідомленням.
    """
    # Розділяємо рядок максимум на чотири частини.
    parts = line.strip().split(maxsplit=3)

    if len(parts) != 4:
        raise ValueError("Неправильна структура рядка")

    date, time, level, message = parts

    # Перевіряємо формат дати та часу.
    from datetime import datetime

    try:
        datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M:%S")
    except ValueError as error:
        raise ValueError("Неправильний формат дати або часу") from error

    # Перевіряємо, чи належить рівень до дозволених.
    if level not in LOG_LEVELS:
        raise ValueError(f"Невідомий рівень логування: {level}")

    return {
        "date": date,
        "time": time,
        "level": level,
        "message": message,
    }


def load_logs(file_path: str) -> list[dict[str, str]]:
    """
    Завантажує лог-файл і повертає список розібраних записів.
    """
    logs = []
    path = Path(file_path)

    # Відкриваємо файл із явним зазначенням кодування.
    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            # Пропускаємо порожні рядки.
            if not line.strip():
                continue

            try:
                logs.append(parse_log_line(line))
            except ValueError as error:
                raise ValueError(
                    f"Помилка у рядку {line_number}: {error}"
                ) from error

    return logs


def filter_logs_by_level(
    logs: list[dict[str, str]],
    level: str
) -> list[dict[str, str]]:
    """
    Фільтрує записи за вказаним рівнем логування.
    """
    # Використовуємо filter() та lambda для фільтрації.
    return list(
        filter(lambda log: log["level"] == level.upper(), logs)
    )


def count_logs_by_level(logs: list[dict[str, str]]) -> dict[str, int]:
    """
    Підраховує кількість записів для кожного рівня логування.
    """
    # Counter підраховує кількість записів кожного рівня.
    counter = Counter(log["level"] for log in logs)

    # Зберігаємо всі рівні, навіть якщо їхня кількість дорівнює нулю.
    return {level: counter[level] for level in LOG_LEVELS}


def display_log_counts(counts: dict[str, int]) -> None:
    """
    Виводить статистику логів у вигляді таблиці.
    """
    print(f"{'Рівень логування':<17} | {'Кількість':<10}")
    print("-" * 18 + "+" + "-" * 11)

    for level, count in counts.items():
        print(f"{level:<17} | {count:<10}")


def main() -> int:
    """
    Головна функція програми.
    """
    # Налаштовуємо аргументи командного рядка.
    parser = argparse.ArgumentParser(
        description="Аналіз лог-файлів"
    )

    parser.add_argument(
        "file_path",
        help="Шлях до лог-файлу"
    )

    parser.add_argument(
        "level",
        nargs="?",
        type=str.upper,
        choices=LOG_LEVELS,
        help="Рівень логування для фільтрації"
    )

    args = parser.parse_args()

    try:
        # Завантажуємо та розбираємо лог-файл.
        logs = load_logs(args.file_path)

        # Підраховуємо кількість записів за рівнями.
        counts = count_logs_by_level(logs)

        # Виводимо загальну статистику.
        display_log_counts(counts)

        # Якщо вказано рівень — виводимо відповідні записи.
        if args.level:
            filtered_logs = filter_logs_by_level(logs, args.level)

            print(f"\nДеталі логів для рівня '{args.level}':")

            for log in filtered_logs:
                print(
                    f"{log['date']} {log['time']} - {log['message']}"
                )

            if not filtered_logs:
                print("Записів не знайдено.")

    except FileNotFoundError:
        print(f"Помилка: файл '{args.file_path}' не знайдено.")
        return 1

    except (OSError, UnicodeError, ValueError) as error:
        print(f"Помилка: {error}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""
Інструкція як запустити скрипт:
1. Комбінація кнопок: win+R
2. Прописати у рядку: cmd ,  потім Enter
3. У терміналі прописати шлях до task_03.py та app.log
3.  Запустити скрипт у терміналі:
* **Тільки статистика:**
    `python task_03.py app.log`
* **Статистика + фільтр помилок:**
    `python task_03.py app.log error`
"""