# Лабораторная работа № 9. Продвинутые структуры данных: словари, множества, генераторы

Основы программирования, группа 861-ТОП863.

## Что лежит в репозитории

- `task1.py` - задание 1: подсчёт частоты слов в тексте и поиск самого частого слова
- `task2.py` - задание 2: уникальные IP-адреса из списка логов (set + sorted)
- `task3.py` - задание 3: бесконечный генератор чисел Фибоначчи (yield, islice)
- `group1_intersection.py`, `group1_intersection.cpp` - групповое задание, вариант 4: пересечение двух списков на Python и C++
- `samost/` - задания для самостоятельной работы
- `ЛР-9-Лапин.docx` и `ЛР-9-Лапин.pdf` - отчёт по лабораторной работе

## Как запускать

Из папки `lab9-programming`:

```bash
python task1.py
python task2.py
python task3.py
python group1_intersection.py
```

## Групповое задание, вариант 4: пересечение списков

Даны два списка. Нужно найти общие элементы без учёта дубликатов, используя множества.

Python:

```bash
python group1_intersection.py
```

Ожидаемый результат: `Общие элементы: [5, 6, 7]`.

C++:

```bash
g++ -std=c++17 -Wall group1_intersection.cpp -o group1_intersection.exe
group1_intersection.exe
```

Результат совпадает с Python: в Python множество даёт `set(a) & set(b)`, в C++ пересечение множеств ищет `std::set_intersection`. В обоих языках результат получается без дубликатов и отсортированным по возрастанию.

## Задания для самостоятельной работы

Все скрипты лежат в `samost/` и запускаются из этой папки:

- `python inventory.py` - инвентарь на словаре: добавление, удаление и обновление количества товара
- `python texts_intersection.py` - слова, которые встречаются в обоих текстах (пересечение множеств)
- `python batch_generator.py` - генератор `batch_generator`, который лениво делит список на части; `batch_split.cpp` - то же самое на C++ через `vector<vector<int>>`
- `python invert_dict.py` - инверсия словаря с учётом дубликатов значений (dict comprehension); `invert_dict.cpp` - то же самое на C++ через `std::map`
- `python log_analysis.py` - анализ `logs.txt`: уникальные IP-адреса и количество запросов со статусом 200
- `python primes_generator.py` - бесконечный генератор простых чисел, первые 20 чисел; `first_primes.cpp` - первые 20 простых чисел на C++ через вектор и цикл

Сборка C++ файлов из папки `samost`:

```bash
g++ -std=c++17 -Wall batch_split.cpp -o batch_split.exe
g++ -std=c++17 -Wall invert_dict.cpp -o invert_dict.exe
g++ -std=c++17 -Wall first_primes.cpp -o first_primes.exe
```
