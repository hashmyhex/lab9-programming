"""
СР 1: инвентарь на словаре (товар -> количество).

почему словарь: у каждого товара своё количество, и по названию товара
количество находится сразу, без перебора всего списка.
"""


def add_item(inventory: dict[str, int], name: str, count: int) -> None:
    """добавляет товар или увеличивает его количество."""
    if count <= 0:
        print(f"Ошибка: количество для товара {name} должно быть больше нуля")
        return
    inventory[name] = inventory.get(name, 0) + count


def remove_item(inventory: dict[str, int], name: str, count: int) -> None:
    """уменьшает количество товара; если стало 0, удаляет товар."""
    if name not in inventory:
        print(f"Ошибка: товара {name} нет в инвентаре")
        return
    if count <= 0 or count > inventory[name]:
        print(f"Ошибка: нельзя списать {count} шт. товара {name}")
        return
    inventory[name] -= count
    if inventory[name] == 0:
        del inventory[name]


def update_item(inventory: dict[str, int], name: str, count: int) -> None:
    """устанавливает точное количество товара."""
    if count < 0:
        print(f"Ошибка: количество для товара {name} не может быть отрицательным")
        return
    if count == 0:
        inventory.pop(name, None)
    else:
        inventory[name] = count


def show_inventory(inventory: dict[str, int]) -> None:
    """печатает инвентарь по порядку названий товаров."""
    if not inventory:
        print("Инвентарь пуст")
        return
    for name in sorted(inventory):
        print(f"  {name}: {inventory[name]} шт.")


def main() -> None:
    """проверяет добавление, обновление и удаление товаров."""
    inventory = {"ручка": 10, "тетрадь": 5}

    print("Начальный инвентарь:")
    show_inventory(inventory)

    add_item(inventory, "карандаш", 7)
    add_item(inventory, "ручка", 5)
    update_item(inventory, "тетрадь", 3)
    remove_item(inventory, "карандаш", 2)
    remove_item(inventory, "линейка", 1)

    print("Инвентарь после изменений:")
    show_inventory(inventory)


if __name__ == "__main__":
    main()
