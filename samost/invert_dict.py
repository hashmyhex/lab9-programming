"""
СР 4: инверсия словаря (значения становятся ключами).

если одно значение встречается у нескольких ключей, складываем ключи
в список, чтобы ничего не потерялось.
"""


def invert_dict(data: dict) -> dict:
    """меняет ключи и значения местами; дубликаты значений собирает в списки."""
    values = set(data.values())
    return {
        value: [key for key in sorted(data) if data[key] == value]
        for value in values
    }


def main() -> None:
    """показывает инверсию словаря с повторяющимся значением."""
    data = {"яблоко": 1, "банан": 2, "вишня": 1}
    inverted = invert_dict(data)

    print("Исходный словарь:")
    for key in sorted(data):
        print(f"  {key}: {data[key]}")
    print("После инверсии:")
    for value in sorted(inverted):
        print(f"  {value}: {', '.join(inverted[value])}")


if __name__ == "__main__":
    main()
