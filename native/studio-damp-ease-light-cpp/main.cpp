#include <iostream>
#include <string>
#include "logic.hpp"

int main() {
    int n;
    if (!(std::cin >> n)) return 0;
    if (n == 0) {
        std::cout << "EMPTY" << std::endl;
        return 0;
    }
    ProcessRecords(n);
    return 0;
}