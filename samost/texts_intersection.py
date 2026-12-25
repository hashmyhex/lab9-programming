"""
СР 2: слова, которые встречаются в обоих текстах (пересечение множеств).

почему множества: set сам убирает повторы, а оператор & находит
только те слова, которые есть и в первом, и во втором тексте.
"""

import re

WORD_PATTERN = re.compile(r"[а-яёa-z]+", re.IGNORECASE)


def words_set(text: str) -> set[str]:
    """возвращает множество слов текста в нижнем регистре."""
    return set(WORD_PATTERN.findall(text.lower()))


def main() -> None:
    """находит общие слова двух текстов и печатает их по алфавиту."""
    first = "Кошка спит на окне, а собака гуляет во дворе."
    second = "Собака и кошка живут в одном дворе."

    common = sorted(words_set(first) & words_set(second))

    print("Первый текст:", first)
    print("Второй текст:", second)
    print("Общие слова:", common)


if __name__ == "__main__":
    main()
