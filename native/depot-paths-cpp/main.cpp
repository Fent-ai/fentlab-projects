#include <iostream>
#include <string>
#include <vector>
#include "logic.hpp"

int main() {
    int n;
    if (!(std::cin >> n)) return 0;
    
    std::vector<Route> routes(n);
    for (int i = 0; i < n; ++i) {
        int a, b, c;
        if (std::cin >> a >> b >> c) {
            routes[i] = {a, b, c};
        }
    }
    
    std::vector<int> results = solve(routes);
    for (int i = 0; i < 10; ++i) {
        std::cout << results[i] << (i == 9 ? "" : " ");
    }
    std::cout << std::endl;
    
    return 0;
}