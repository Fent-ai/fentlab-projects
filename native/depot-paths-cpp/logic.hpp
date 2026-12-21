#ifndef LOGIC_HPP
#define LOGIC_HPP

#include <vector>

struct Route {
    int a, b, cost;
};

std::vector<int> solve(const std::vector<Route>& routes);

#endif