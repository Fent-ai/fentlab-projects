#include "logic.hpp"
#include <iostream>

void ProcessRecords(int n) {
    int f = 0;
    for (int i = 0; i < n; ++i) {
        int x;
        if (!(std::cin >> x)) break;
        f = (f + x) / 2;
        int q = (f * f * (3069 - 2 * f)) / 1046529;
        int red = (255 * q) / 1023;
        int green = (160 * q) / 1023;
        int blue = 255 - red;
        std::cout << red << " " << green << " " << blue << "\n";
    }
}