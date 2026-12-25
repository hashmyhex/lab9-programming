// СР 3: разбиение списка на части по size элементов (C++)
// в C++ генератора нет, поэтому функция сразу возвращает vector<vector<int>>

#include <iostream>
#include <stdexcept>
#include <vector>
#include <windows.h>  // чтобы русские буквы в консоли не ломались

std::vector<std::vector<int>> splitIntoBatches(const std::vector<int>& items,
                                               size_t size) {
    if (size == 0) {
        throw std::invalid_argument("размер части должен быть больше нуля");
    }
    std::vector<std::vector<int>> batches;
    std::vector<int> current;
    for (int item : items) {
        current.push_back(item);
        if (current.size() == size) {
            batches.push_back(current);
            current.clear();
        }
    }
    if (!current.empty()) {
        batches.push_back(current);
    }
    return batches;
}

void printVector(const std::vector<int>& values) {
    std::cout << "[";
    for (size_t i = 0; i < values.size(); ++i) {
        if (i > 0) std::cout << ", ";
        std::cout << values[i];
    }
    std::cout << "]";
}

void printBatches(const std::vector<std::vector<int>>& batches) {
    for (const auto& batch : batches) {
        std::cout << "  ";
        printVector(batch);
        std::cout << "\n";
    }
}

int main() {
    SetConsoleCP(CP_UTF8);
    SetConsoleOutputCP(CP_UTF8);

    std::vector<int> numbers = {1, 2, 3, 4, 5, 6, 7};

    std::cout << "Список: ";
    printVector(numbers);
    std::cout << "\n";
    std::cout << "Части по 3:\n";
    printBatches(splitIntoBatches(numbers, 3));
    std::cout << "Части по 5:\n";
    printBatches(splitIntoBatches(numbers, 5));
    return 0;
}
