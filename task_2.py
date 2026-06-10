"""Задача 2: Фильтрация данных студентов."""

from pathlib import Path

STUDENTS_FILE = Path(__file__).parent / "students.txt"
RESULT_FILE = Path(__file__).parent / "result.txt"

SAMPLE_DATA = """Иванов Иван:5,4,3,5
Петров Петр:4,3,4,4
Сидорова Мария:5,5,5,5
Козлов Алексей:3,3,4,3
Смирнова Анна:5,4,5,4
"""


def ensure_students_file() -> None:
    """Создаёт файл students.txt, если он отсутствует."""
    if not STUDENTS_FILE.exists():
        with STUDENTS_FILE.open("w", encoding="utf-8") as file:
            file.write(SAMPLE_DATA.strip())
        print(f"Создан файл с примерами: {STUDENTS_FILE}")


def parse_students() -> list[tuple[str, float]]:
    """Читает файл и возвращает список (имя, средний балл)."""
    students: list[tuple[str, float]] = []

    with STUDENTS_FILE.open("r", encoding="utf-8") as file:
        for line_num, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue

            if ":" not in line:
                print(f"Предупреждение: строка {line_num} пропущена (неверный формат).")
                continue

            name, grades_str = line.split(":", 1)
            name = name.strip()

            try:
                grades = [float(g.strip()) for g in grades_str.split(",") if g.strip()]
            except ValueError:
                print(f"Предупреждение: строка {line_num} пропущена (ошибка в оценках).")
                continue

            if not grades:
                print(f"Предупреждение: у {name} нет оценок.")
                continue

            average = sum(grades) / len(grades)
            students.append((name, average))

    return students


def main() -> None:
    print("=== Фильтрация студентов ===\n")
    ensure_students_file()

    students = parse_students()
    if not students:
        print("Нет данных для обработки.")
        return

    above_threshold = [(name, avg) for name, avg in students if avg > 4.0]

    with RESULT_FILE.open("w", encoding="utf-8") as file:
        for name, avg in above_threshold:
            file.write(f"{name}:{avg:.2f}\n")

    print(f"Студентов со средним баллом > 4.0: {len(above_threshold)}")
    print(f"Результат записан в: {RESULT_FILE}\n")

    for name, avg in above_threshold:
        print(f"  {name} — средний балл: {avg:.2f}")

    best_name, best_avg = max(students, key=lambda item: item[1])
    print(f"\nСтудент с наивысшим средним баллом: {best_name} ({best_avg:.2f})")


if __name__ == "__main__":
    main()
