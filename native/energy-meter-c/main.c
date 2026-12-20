#include <stdio.h>
#include <stdlib.h>
#include "logic.h"

int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    if (n < 0 || n > 100) return 0;
    
    process_records(n);
    return 0;
}