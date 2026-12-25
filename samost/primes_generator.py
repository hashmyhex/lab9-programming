"""
СР 6: бесконечный генератор простых чисел.

почему проверяем делители только до корня:
если у числа есть делитель больше корня, то есть и парный делитель меньше корня.
"""

from collections.abc import Iterator
from itertools import islice


def is_prime(number: int) -> bool:
    """возвращает True, если число простое."""
    if number < 2:
        return False
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


def primes() -> Iterator[int]:
    """бесконечно выдаёт простые числа по возрастанию."""
    number = 2
    while True:
        if is_prime(number):
            yield number
        number += 1


def main() -> None:
    """выводит первые 20 простых чисел."""
    first_twenty = list(islice(primes(), 20))

    print("Первые 20 простых чисел:")
    print(first_twenty)


if __name__ == "__main__":
    main()
