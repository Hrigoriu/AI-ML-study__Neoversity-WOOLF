import sys
from collections import defaultdict


def parse_log_line(line: str) -> dict:
    """
    Створимо функцію, яка парсить один рядок логу та повертає словник з його компонентами.   
    Очікуваний формат: 'YYYY-MM-DD HH:MM:SS LEVEL Message'
    """
    try:
        # Розділяємо рядок на 4 частини: дата, час, рівень, повідомлення
        parts = line.split(' ', 3)
        if len(parts) < 4:
            # Обробка випадку, якщо рядок має неправильний формат
            return None
            
        return {
            "date": parts[0],
            "time": parts[1],
            "level": parts[2],
            "message": parts[3].strip()  # Видаляємо зайві пробіли/переноси рядка
        }
    except Exception as e:
        # Обробка будь-яких неочікуваних помилок при парсингу
        print(f"Помилка парсингу рядка: {line} - {e}")
        return None


def load_logs(file_path: str) -> list:
    """
    Створимо функцію, яка завантажує лог-файл, парсить кожен рядок і повертає список словників.
    """
    logs = []
    try:
        with open(file_path, 'r') as file:
            for line in file:
                if line.strip():  # Переконуємося, що рядок не порожній
                    parsed_line = parse_log_line(line)
                    if parsed_line:
                        logs.append(parsed_line)
    except FileNotFoundError:
        print(f"Помилка: Файл '{file_path}' не знайдено.")
        sys.exit(1)  # Вихід зі скрипту з кодом помилки
    except Exception as e:
        print(f"Виникла помилка при читанні файлу: {e}")
        sys.exit(1)
        
    return logs


def count_logs_by_level(logs: list) -> dict:
    """
    Створимо функція, яка відраховує кількість записів для кожного рівня логування.
    """
    # Використовуємо defaultdict для зручного підрахунку
    counts = defaultdict(int)
    for log in logs:
        counts[log["level"]] += 1
    return counts


def filter_logs_by_level(logs: list, level: str) -> list:
    """
    Створимо функція, яка фільтрує список логів за вказаним рівнем (без врахування регістру).
    """
    level_lower = level.lower()
    return [log for log in logs if log["level"].lower() == level_lower]


def display_log_counts(counts: dict):
    """
    Створимо функція, яка форматує та виводить результати підрахунку у вигляді таблиці.
    """
    print("Рівень логування | Кількість")
    print("-----------------|----------")
    for level, count in sorted(counts.items()):
        # {level:<16} - вирівнювання тексту по лівому краю, 16 символів
        print(f"{level:<16} | {count}")


def main():
    """
    Головна функція скрипту.
    """
    # Перевірка кількості аргументів
    if len(sys.argv) < 2:
        print("Використання: python log_parser.py /path/to/logfile.log [level]")
        print("Де [level] - необов'язковий рівень логування (наприклад, INFO, ERROR).")
        sys.exit(1)

    file_path = sys.argv[1]
    
    # Визначимо, чи був наданий рівень логування
    log_level_to_filter = None
    if len(sys.argv) > 2:
        log_level_to_filter = sys.argv[2]

    # Завантажимо та проаналізуємо логи
    logs = load_logs(file_path)
    
    if logs:
        # 1. Завжди виводимо загальну статистику
        counts = count_logs_by_level(logs)
        display_log_counts(counts)
        
        # 2. Якщо вказано рівень - виводимо деталі
        if log_level_to_filter:
            filtered_logs = filter_logs_by_level(logs, log_level_to_filter)
            
            print(f"\nДеталі логів для рівня '{log_level_to_filter.upper()}':")
            if filtered_logs:
                for log in filtered_logs:
                    print(f"{log['date']} {log['time']} - {log['message']}")
            else:
                print(f"Записи з рівнем '{log_level_to_filter.upper()}' не знайдені.")


if __name__ == "__main__":
    main()
