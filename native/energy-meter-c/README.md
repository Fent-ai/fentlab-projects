# Energy meter reconciler

Offline command-line application. Read a decimal count N (0..100) on the first line of stdin, then N valid records, one per line. Use single spaces between fields, ordinary decimal integers, and only the requested lines on stdout. No prompts. Each record has seconds watts for an interval, with duration 1..86400 and power 0..100000. Sum the durations and accumulate seconds times watts in 64-bit integers. Print four integers on one line giving total seconds, whole watt-hours (3600 watt-seconds each), remaining watt-seconds after converting the total, and peak watts. Use zero for an empty peak. Convert after summing all intervals.

## Build and run

This is generated source for review. Keep it in an isolated offline sandbox. The verified build uses C17 (GCC 14).

    gcc -std=c17 main.c logic.c -lm -o tool
    ./tool

## Try a case

The accumulator carries fractions of a watt-hour across readings. Each input is a full interval, so consecutive readings must describe disjoint time spans.

Input

```text
3
1200 100
600 80
1800 200
```

Expected output

```text
3600 146 2400 200
```

Gemma 4 12B generated the source. It passed four practice examples and four independent cases in isolated offline containers. Coverage is limited to the stated contract.
