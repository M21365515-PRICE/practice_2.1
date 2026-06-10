"""Задача 3: CSV-обработка товаров."""

import csv
from pathlib import Path

PRODUCTS_FILE = Path(__file__).parent / "products.csv"

HEADERS = ["Название", "Цена", "Количество"]

SAMPLE_ROWS = [
    ["Яблоки", "100", "50"],
    ["Бананы", "80", "30"],
    ["Молоко", "120", "20"],
    ["Хлеб", "40", "100"],
]


def ensure_products_file() -> None:
    """Создаёт products.csv с начальными данными."""
    if not PRODUCTS_FILE.exists():
        with PRODUCTS_FILE.open("w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)
            writer.writerows(SAMPLE_ROWS)
        print(f"Создан файл: {PRODUCTS_FILE}")


def load_products() -> list[dict[str, str]]:
    """Загружает товары из CSV."""
    with PRODUCTS_FILE.open("r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def save_products(products: list[dict[str, str]]) -> None:
    """Сохраняет товары в CSV."""
    with PRODUCTS_FILE.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(products)
    print("Данные сохранены в products.csv")


def show_products(products: list[dict[str, str]]) -> None:
    """Выводит список товаров."""
    if not products:
        print("Список товаров пуст.")
        return
    print("\n--- Товары на складе ---")
    for item in products:
        print(f"  {item['Название']}: цена {item['Цена']}, кол-во {item['Количество']}")


def add_product(products: list[dict[str, str]]) -> None:
    """Добавляет новый товар."""
    name = input("Введите название товара: ").strip()
    if not name:
        print("Ошибка: название не может быть пустым.")
        return

    try:
        price = float(input("Введите цену: ").replace(",", "."))
        quantity = int(input("Введите количество: "))
        if price < 0 or quantity < 0:
            raise ValueError
    except ValueError:
        print("Ошибка: введите корректные числовые значения (цена ≥ 0, количество ≥ 0).")
        return

    products.append({"Название": name, "Цена": str(price), "Количество": str(quantity)})
    print(f"Товар «{name}» добавлен.")


def search_product(products: list[dict[str, str]]) -> None:
    """Ищет товар по названию."""
    query = input("Введите название для поиска: ").strip().lower()
    if not query:
        print("Ошибка: введите название для поиска.")
        return

    found = [p for p in products if query in p["Название"].lower()]
    if not found:
        print("Товары не найдены.")
        return

    print(f"\nНайдено товаров: {len(found)}")
    for item in found:
        print(f"  {item['Название']}: цена {item['Цена']}, кол-во {item['Количество']}")


def total_cost(products: list[dict[str, str]]) -> None:
    """Рассчитывает общую стоимость товаров на складе."""
    total = 0.0
    for item in products:
        try:
            total += float(item["Цена"]) * int(item["Количество"])
        except ValueError:
            print(f"Предупреждение: пропущен товар «{item['Название']}» (некорректные данные).")
    print(f"\nОбщая стоимость всех товаров на складе: {total:.2f} руб.")


def main() -> None:
    print("=== Управление товарами (CSV) ===\n")
    ensure_products_file()
    products = load_products()

    menu = {
        "1": ("Показать все товары", lambda: show_products(products)),
        "2": ("Добавить товар", lambda: add_product(products)),
        "3": ("Поиск по названию", lambda: search_product(products)),
        "4": ("Общая стоимость склада", lambda: total_cost(products)),
        "5": ("Сохранить и выйти", None),
    }

    while True:
        print("\n--- Меню ---")
        for key, (label, _) in menu.items():
            print(f"  {key}. {label}")

        choice = input("\nВыберите пункт меню: ").strip()
        if choice == "5":
            save_products(products)
            print("До свидания!")
            break
        if choice in menu and menu[choice][1]:
            menu[choice][1]()
        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()
