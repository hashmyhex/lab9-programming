// СР 6: первые N простых чисел через вектор и цикл (C++)
// бесконечный генератор в C++ не делаем: ограничиваемся N числами

#include <iostream>
#include <vector>
#include <windows.h>  // чтобы русские буквы в консоли не ломались

bool isPrime(int number) {
    if (number < 2) return false;
    for (int divisor = 2; divisor * divisor <= number; ++divisor) {
        if (number % divisor == 0) return false;
    }
    return true;
}

std::vector<int> firstPrimes(int count) {
    std::vector<int> result;
    int number = 2;
    while (static_cast<int>(result.size()) < count) {
        if (isPrime(number)) {
            result.push_back(number);
        }
        ++number;
    }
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

int main() {
    SetConsoleCP(CP_UTF8);
    SetConsoleOutputCP(CP_UTF8);

    std::vector<int> primes = firstPrimes(20);
    std::cout << "Первые 20 простых чисел:\n";
    printVector(primes);
    std::cout << "\n";
    return 0;
}
