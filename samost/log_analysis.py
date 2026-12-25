"""
СР 5: анализ логов - уникальные IP и количество успешных запросов (статус 200).

почему используем set и словарь:
set хранит уникальные IP-адреса, а словарь - сколько запросов 200 у каждого IP.
"""

import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_PATH = os.path.join(BASE_DIR, "logs.txt")

LINE_PATTERN = re.compile(
    r"^(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+(?P<status>\d{3})$"
)


def analyze_log(path: str) -> tuple[set[str], dict[str, int], int, int]:
    """читает лог и возвращает уникальные IP, счётчики 200, число строк и ошибок."""
    unique_ips = set()
    success = {}
    total = 0
    bad = 0
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            match = LINE_PATTERN.match(line)
            if match is None:
                bad += 1
                continue
            ip = match.group("ip")
            status = match.group("status")
            total += 1
            unique_ips.add(ip)
            if status == "200":
                success[ip] = success.get(ip, 0) + 1
    return unique_ips, success, total, bad


def main() -> None:
    """печатает уникальные IP и количество запросов 200 от каждого адреса."""
    try:
        unique_ips, success, total, bad = analyze_log(LOG_PATH)
    except FileNotFoundError:
        print(f"Ошибка: файл не найден: {LOG_PATH}")
        return

    print(f"Файл: {os.path.basename(LOG_PATH)}")
    print(f"Всего записей: {total}")
    print(f"Пропущено строк: {bad}")
    print(f"Уникальные IP ({len(unique_ips)}):")
    for ip in sorted(unique_ips):
        print(" ", ip)
    print("Запросы со статусом 200:")
    for ip in sorted(success):
        print(f"  {ip}: {success[ip]}")
    print(f"Всего запросов 200: {sum(success.values())}")


if __name__ == "__main__":
    main()
