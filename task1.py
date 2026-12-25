"""
задание 1: подсчёт частоты слов в тексте и поиск самого частого слова.

почему слова приводим к нижнему регистру:
слово "Python" и "python" в тексте - это одно и то же слово.
"""

import re
from collections import Counter

WORD_PATTERN = re.compile(r"[а-яёa-z]+", re.IGNORECASE)


def count_words(text: str) -> Counter:
    """считает, сколько раз встречается каждое слово в тексте."""
    words = WORD_PATTERN.findall(text.lower())
    return Counter(words)


def most_common_word(text: str) -> tuple[str, int]:
    """возвращает самое частое слово и количество его вхождений."""
    counts = count_words(text)
    if not counts:
        return "", 0
    word, count = counts.most_common(1)[0]
    return word, count


def main() -> None:
    """считает частоту слов в примере текста и печатает результат."""
    text = (
        "Python - это язык программирования. Python удобный, "
        "и на Python пишут программы."
    )
    word, count = most_common_word(text)
    counts = count_words(text)

    print("Текст:", text)
    print("Всего слов:", sum(counts.values()))
    print("Самое частое слово:", word)
    print("Встречается раз:", count)
    print("Топ-3 слова:")
    for word, count in counts.most_common(3):
        print(f"  {word}: {count}")


if __name__ == "__main__":
    main()
