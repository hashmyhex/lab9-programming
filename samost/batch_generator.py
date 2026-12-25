"""
СР 3: генератор batch_generator, который разбивает список на части.

почему генератор: он отдаёт подсписки по одному и не создаёт сразу
целый список списков, поэтому для больших данных это экономнее.
"""

from collections.abc import Iterable, Iterator


def batch_generator(items: Iterable, size: int) -> Iterator[list]:
    """делит последовательность на списки по size элементов."""
    if size <= 0:
        raise ValueError("размер части должен быть больше нуля")
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


def main() -> None:
    """показывает разбиение списка на части разного размера."""
    numbers = [1, 2, 3, 4, 5, 6, 7]

    print("Список:", numbers)
    print("Части по 3:")
    for part in batch_generator(numbers, 3):
        print(" ", part)
    print("Части по 5:")
    for part in batch_generator(numbers, 5):
        print(" ", part)


if __name__ == "__main__":
    main()
