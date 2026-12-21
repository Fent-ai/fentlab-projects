#include "logic.hpp"
#include <algorithm>

std::vector<int> solve(const std::vector<Route>& routes) {
    const int INF = 1000000000;
    std::vector<int> dist(10, INF);
    dist[0] = 0;

    // Bellman-Ford style relaxation since N is small
    for (int i = 0; i < 10; ++i) {
        bool changed = false;
        for (const auto& r : routes) {
            if (dist[r.a] != INF) {
                if (dist[r.a] + r.cost < dist[r.b]) {
                    dist[r.b] = dist[r.a] + r.cost;
                    changed = true;
                }
            }
            if (dist[r.b] != INF) {
                if (dist[r.b] + r.cost < dist[r.a]) {
                    dist[r.a] = dist[r.b] + r.cost;
                    changed = true;
                }
            }
        }
        if (!changed) break;
    }

    for (int i = 0; i < 10; ++i) {
        if (dist[i] == INF) dist[i] = -1;
    }
    return dist;
}