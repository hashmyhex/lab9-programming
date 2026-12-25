// СР 4: инверсия словаря (C++)
// значения становятся ключами, а ключи с одинаковым значением попадают в vector

#include <iostream>
#include <map>
#include <string>
#include <vector>
#include <windows.h>  // чтобы русские буквы в консоли не ломались

std::map<int, std::vector<std::string>> invertDict(
    const std::map<std::string, int>& data) {
    std::map<int, std::vector<std::string>> result;
    for (const auto& pair : data) {
        result[pair.second].push_back(pair.first);
    }
    return result;
}

int main() {
    SetConsoleCP(CP_UTF8);
    SetConsoleOutputCP(CP_UTF8);

    std::map<std::string, int> data = {
        {"вишня", 1},
        {"банан", 2},
        {"яблоко", 1},
    };
    std::map<int, std::vector<std::string>> inverted = invertDict(data);

    std::cout << "Исходный словарь:\n";
    for (const auto& pair : data) {
        std::cout << "  " << pair.first << ": " << pair.second << "\n";
    }
    std::cout << "После инверсии:\n";
    for (const auto& pair : inverted) {
        std::cout << "  " << pair.first << ": ";
        for (size_t i = 0; i < pair.second.size(); ++i) {
            if (i > 0) std::cout << ", ";
            std::cout << pair.second[i];
        }
        std::cout << "\n";
    }
    return 0;
}
