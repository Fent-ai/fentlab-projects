# Depot route planner

Offline command-line application. Read a decimal count N (0..100) on the first line of stdin, then N valid records, one per line. Use single spaces between fields, ordinary decimal integers, and only the requested lines on stdout. No prompts. There are ten depots numbered 0..9. Each record has a b cost for a two-way route joining distinct depots a and b with cost 1..10000. There may be parallel routes. Print a single line of ten integers in depot order 0..9 giving the minimum total route cost from 0 to each depot. Routes may use intermediate depots. Print 0 for depot 0 and -1 for each unreachable depot.

## Build and run

This is generated source for review. Keep it in an isolated offline sandbox. The verified build uses C++20 (G++ 14).

    g++ -std=c++20 main.cpp logic.cpp -o tool
    ./tool

## Try a case

The direct route to depot 2 costs 20. Traveling through depot 1 costs 11. This bounded exercise assumes valid input. The program uses depot IDs as array indices without checking them, so only use the documented 0–9 range and trusted examples in an offline sandbox.

Input

```text
4
0 1 8
1 2 3
0 2 20
2 4 2
```

Expected output

```text
0 8 11 -1 13 -1 -1 -1 -1 -1
```

Gemma 4 12B generated the source. It passed four practice examples and four independent cases in isolated offline containers. Coverage is limited to the stated contract.
