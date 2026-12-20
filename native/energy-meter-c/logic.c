#include "logic.h"
#include <stdio.h>

void process_records(int n) {
    long long total_seconds = 0;
    long long total_watt_seconds = 0;
    int peak_watts = 0;

    for (int i = 0; i < n; i++) {
        long long seconds, watts;
        if (scanf("%lld %lld", &seconds, &watts) == 2) {
            total_seconds += seconds;
            total_watt_seconds += (seconds * watts);
            if ((int)watts > peak_watts) {
                peak_watts = (int)watts;
            }
        }
    }

    long long total_watt_hours = total_watt_seconds / 3600;
    long long remaining_watt_seconds = total_watt_seconds % 3600;

    printf("%lld %lld %lld %d\n", total_seconds, total_watt_hours, remaining_watt_seconds, peak_watts);
}