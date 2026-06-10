"""Задача 5: Система учёта книг в библиотеке."""

import json
from pathlib import Path

LIBRARY_FILE = Path(__file__).parent / "library.json"
EXPORT_FILE = Path(__file__).parent / "available_books.txt"


def load_library() -> dict:
    """Загружает данные библиотеки из JSON."""
    if not LIBRARY_FILE.exists():
        return {"books": [], "next_id": 1}
    try:
        with LIBRARY_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if "books" not in data:
            data["books"] = []
        if "next_id" not in data:
            data["next_id"] = max((b.get("id", 0) for b in data["books"]), default=0) + 1
        return data
    except (json.JSONDecodeError, OSError) as exc:
        print(f"Ошибка чтения библиотеки: {exc}")
        return {"books": [], "next_id": 1}


def save_library(data: dict) -> None:
    """Сохраняет данные в JSON-файл."""
    with LIBRARY_FILE.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    print("Изменения сохранены в library.json")


def show_all_books(data: dict) -> None:
    """Показывает все книги."""
    books = data["books"]
    if not books:
        print("Библиотека пуста.")
        return
    print("\n--- Все книги ---")
    for book in books:
        status = "доступна" if book.get("available", True) else "взята"
        print(
            f"  ID {book['id']}: «{book['title']}» — {book['author']} "
            f"({book.get('year', '—')}), статус: {status}"
        )


def search_books(data: dict) -> None:
    """Поиск по автору или названию."""
    query = input("Введите название или автора для поиска: ").strip().lower()
    if not query:
        print("Ошибка: введите поисковый запрос.")
        return

    found = [
        b for b in data["books"]
        if query in b["title"].lower() or query in b["author"].lower()
    ]
    if not found:
        print("Книги не найдены.")
        return

    print(f"\nНайдено: {len(found)}")
    for book in found:
        status = "доступна" if book.get("available", True) else "взята"
        print(f"  ID {book['id']}: «{book['title']}» — {book['author']}, {status}")


def add_book(data: dict) -> None:
    """Добавляет новую книгу."""
    title = input("Название: ").strip()
    author = input("Автор: ").strip()
    if not title or not author:
        print("Ошибка: название и автор обязательны.")
        return

    year_str = input("Год издания (необязательно): ").strip()
    year = None
    if year_str:
        try:
            year = int(year_str)
        except ValueError:
            print("Предупреждение: год не сохранён (некорректное значение).")

    book = {
        "id": data["next_id"],
        "title": title,
        "author": author,
        "year": year,
        "available": True,
    }
    data["books"].append(book)
    data["next_id"] += 1
    save_library(data)
    print(f"Книга добавлена с ID {book['id']}.")


def change_status(data: dict) -> None:
    """Меняет статус доступности книги."""
    try:
        book_id = int(input("Введите ID книги: ").strip())
    except ValueError:
        print("Ошибка: введите числовой ID.")
        return

    book = next((b for b in data["books"] if b["id"] == book_id), None)
    if not book:
        print(f"Книга с ID {book_id} не найдена.")
        return

    book["available"] = not book.get("available", True)
    status = "доступна" if book["available"] else "взята"
    save_library(data)
    print(f"Книга «{book['title']}» теперь: {status}")


def delete_book(data: dict) -> None:
    """Удаляет книгу по ID."""
    try:
        book_id = int(input("Введите ID книги для удаления: ").strip())
    except ValueError:
        print("Ошибка: введите числовой ID.")
        return

    for index, book in enumerate(data["books"]):
        if book["id"] == book_id:
            removed = data["books"].pop(index)
            save_library(data)
            print(f"Книга «{removed['title']}» удалена.")
            return
    print(f"Книга с ID {book_id} не найдена.")


def export_available(data: dict) -> None:
    """Экспортирует доступные книги в текстовый файл."""
    available = [b for b in data["books"] if b.get("available", True)]
    with EXPORT_FILE.open("w", encoding="utf-8") as file:
        file.write("Доступные книги в библиотеке\n")
        file.write("=" * 40 + "\n")
        for book in available:
            year = book.get("year") or "—"
            file.write(f"ID {book['id']}: «{book['title']}» — {book['author']} ({year})\n")

    print(f"Экспортировано {len(available)} книг в {EXPORT_FILE}")


def main() -> None:
    print("=== Система учёта книг ===\n")
    data = load_library()

    menu = {
        "1": ("Просмотр всех книг", lambda: show_all_books(data)),
        "2": ("Поиск по автору/названию", lambda: search_books(data)),
        "3": ("Добавить книгу", lambda: add_book(data)),
        "4": ("Изменить статус (взята/возвращена)", lambda: change_status(data)),
        "5": ("Удалить книгу", lambda: delete_book(data)),
        "6": ("Экспорт доступных книг", lambda: export_available(data)),
        "7": ("Выход", None),
    }

    while True:
        print("\n--- Меню ---")
        for key, (label, _) in menu.items():
            print(f"  {key}. {label}")

        choice = input("\nВыберите пункт: ").strip()
        if choice == "7":
            print("До свидания!")
            break
        if choice in menu and menu[choice][1]:
            menu[choice][1]()
        else:
            print("Неверный выбор.")


if __name__ == "__main__":
    main()
