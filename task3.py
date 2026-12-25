"""
задание 3: бесконечный генератор чисел Фибоначчи.

почему генератор не занимает много памяти:
он хранит только два последних числа и выдаёт следующее по запросу.
"""

from collections.abc import Iterator
from itertools import islice


def fibonacci() -> Iterator[int]:
    """бесконечный генератор чисел Фибоначчи: 0, 1, 1, 2, 3, 5, ..."""
    first, second = 0, 1
    while True:
        yield first
        first, second = second, first + second


def main() -> None:
    """выводит первые 10 чисел Фибоначчи из бесконечного генератора."""
    numbers = list(islice(fibonacci(), 10))

    print("Первые 10 чисел Фибоначчи:")
    print(numbers)


if __name__ == "__main__":
    main()
