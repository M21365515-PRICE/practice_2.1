"""Задача 4: Калькулятор с логированием."""

from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).parent / "calculator.log"
LAST_OPS_COUNT = 5


def read_last_operations(count: int = LAST_OPS_COUNT) -> list[str]:
    """Читает последние операции из лог-файла."""
    if not LOG_FILE.exists():
        return []
    with LOG_FILE.open("r", encoding="utf-8") as file:
        lines = [line.rstrip("\n") for line in file if line.strip()]
    return lines[-count:]


def show_last_operations() -> None:
    """Показывает последние 5 операций."""
    operations = read_last_operations()
    print("\n--- Последние операции ---")
    if not operations:
        print("  Лог пуст.")
    else:
        for op in operations:
            print(f"  {op}")


def log_operation(expression: str, result: float) -> None:
    """Записывает операцию в лог-файл."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {expression} = {result}"
    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(line + "\n")
    print(f"Записано в лог: {line}")


def clear_log() -> None:
    """Очищает лог-файл."""
    with LOG_FILE.open("w", encoding="utf-8") as file:
        file.write("")
    print("Лог-файл очищен.")


def get_number(prompt: str) -> float | None:
    """Запрашивает число у пользователя."""
    try:
        value = input(prompt).strip().replace(",", ".")
        return float(value)
    except ValueError:
        print("Ошибка: введите корректное число.")
        return None


def calculate(a: float, b: float, operation: str) -> float | None:
    """Выполняет арифметическую операцию."""
    ops = {
        "+": lambda x, y: x + y,
        "-": lambda x, y: x - y,
        "*": lambda x, y: x * y,
        "/": lambda x, y: x / y,
    }
    if operation not in ops:
        print("Ошибка: допустимые операции: +, -, *, /")
        return None
    if operation == "/" and b == 0:
        print("Ошибка: деление на ноль невозможно.")
        return None
    return ops[operation](a, b)


def perform_calculation() -> None:
    """Запрашивает данные и выполняет вычисление."""
    a = get_number("Введите первое число: ")
    if a is None:
        return
    b = get_number("Введите второе число: ")
    if b is None:
        return
    operation = input("Введите операцию (+, -, *, /): ").strip()

    result = calculate(a, b, operation)
    if result is None:
        return

    if result == int(result):
        result_str = str(int(result))
    else:
        result_str = str(result)

    expression = f"{a} {operation} {b}"
    print(f"\nРезультат: {expression} = {result_str}")
    log_operation(expression, float(result_str))


def main() -> None:
    print("=== Калькулятор с логированием ===")
    show_last_operations()

    menu = {
        "1": "Выполнить вычисление",
        "2": "Показать последние операции",
        "3": "Очистить лог",
        "4": "Выход",
    }

    while True:
        print("\n--- Меню ---")
        for key, label in menu.items():
            print(f"  {key}. {label}")

        choice = input("\nВыберите пункт: ").strip()
        if choice == "1":
            perform_calculation()
        elif choice == "2":
            show_last_operations()
        elif choice == "3":
            confirm = input("Очистить лог? (да/нет): ").strip().lower()
            if confirm in ("да", "д", "yes", "y"):
                clear_log()
            else:
                print("Отменено.")
        elif choice == "4":
            print("До свидания!")
            break
        else:
            print("Неверный выбор.")


if __name__ == "__main__":
    main()
