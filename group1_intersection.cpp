// групповое задание, вариант 4: пересечение двух списков (C++)
// общие элементы без дубликатов ищем через std::set:
// set хранит только уникальные числа и сразу сортирует их по возрастанию

#include <iostream>
#include <set>
#include <vector>
#include <algorithm>
#include <iterator>
#include <windows.h>  // чтобы русские буквы в консоли не ломались

std::set<int> commonElements(const std::vector<int>& first,
                             const std::vector<int>& second) {
    std::set<int> firstSet(first.begin(), first.end());
    std::set<int> secondSet(second.begin(), second.end());
    std::set<int> result;
    std::set_intersection(firstSet.begin(), firstSet.end(),
                          secondSet.begin(), secondSet.end(),
                          std::inserter(result, result.begin()));
    return result;
}

void printVector(const std::vector<int>& values) {
    std::cout << "[";
    for (size_t i = 0; i < values.size(); ++i) {
        if (i > 0) std::cout << ", ";
        std::cout << values[i];
    }
    std::cout << "]";
}

void printSet(const std::set<int>& values) {
    std::vector<int> list(values.begin(), values.end());
    printVector(list);
}

int main() {
    SetConsoleCP(CP_UTF8);
    SetConsoleOutputCP(CP_UTF8);

    std::vector<int> a = {1, 2, 3, 4, 5, 6, 7};
    std::vector<int> b = {5, 6, 7, 8, 9, 10};
    std::set<int> result = commonElements(a, b);

    std::cout << "Первый список: ";
    printVector(a);
    std::cout << "\n";
    std::cout << "Второй список: ";
    printVector(b);
    std::cout << "\n";
    std::cout << "Общие элементы: ";
    printSet(result);
    std::cout << "\n";
    return 0;
}
