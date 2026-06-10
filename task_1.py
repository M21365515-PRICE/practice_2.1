"""Задача 1: Базовый анализ текста."""

from pathlib import Path

TEXT_FILE = Path(__file__).parent / "text.txt"

SAMPLE_LINES = [
    "Программирование на Python — увлекательное занятие.",
    "Работа с файлами — важный навык разработчика.",
    "Анализ текста помогает понять структуру данных.",
    "Каждая строка может содержать разное количество слов.",
    "Самая длинная строка определяется по числу символов.",
]


def create_text_file() -> None:
    """Создаёт файл text.txt с пятью строками текста."""
    with TEXT_FILE.open("w", encoding="utf-8") as file:
        file.write("\n".join(SAMPLE_LINES))
    print(f"Файл создан: {TEXT_FILE}")


def analyze_text() -> None:
    """Читает файл и выводит статистику по тексту."""
    if not TEXT_FILE.exists():
        print("Файл text.txt не найден. Создаю файл...")
        create_text_file()

    with TEXT_FILE.open("r", encoding="utf-8") as file:
        lines = [line.rstrip("\n") for line in file.readlines()]

    if not lines:
        print("Файл пуст. Невозможно выполнить анализ.")
        return

    word_count = sum(len(line.split()) for line in lines if line.strip())
    longest_line = max(lines, key=len)

    print("\n=== Результаты анализа ===")
    print(f"Количество строк: {len(lines)}")
    print(f"Количество слов: {word_count}")
    print(f"Самая длинная строка ({len(longest_line)} символов):")
    print(f"  {longest_line}")


def main() -> None:
    print("=== Анализ текста ===\n")
    create_text_file()
    analyze_text()


if __name__ == "__main__":
    main()
