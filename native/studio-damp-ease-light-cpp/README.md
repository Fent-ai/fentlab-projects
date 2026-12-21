# From a gesture to a light

A controller sends a value every frame. Feeding raw values directly to a light makes tiny movements visible as flicker. This C++20 filter blends each new sample with the preceding filtered value and applies an integer smoothstep curve. It prints a blue-to-amber RGB sequence.

![A 24-frame step response with the controller input, RGB channel traces and a color strip](response.svg)

The input jumps from 0 to 1023 on frame 5 and returns to 0 on frame 15. Watch the color strip below the graph. The first frame of either transition is almost purple. Within five samples, the output settles at amber `(254, 159, 1)` or blue `(0, 0, 255)`.

Why does the red channel stop one count short of 255? Starting from zero, the filter discards the fractional part of each average. Once its state reaches 1022, averaging it with 1023 still gives 1022 after truncation.

[Inspect every input and RGB triple](response.csv) · [Open the full-size plot](response.svg)

## Build and verify

Use an isolated build environment with a C++20 compiler, CMake 3.20 or newer and Python 3.9 or newer. The chart generator uses only the Python standard library.

```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTING=ON
cmake --build build --parallel 1
ctest --test-dir build --output-on-failure
```

CTest runs the compiled program on the example below, an empty sequence, the input boundaries and the complete 24-frame response. The last test checks that both committed artifacts match the executable's output. The first three use fixed expected outputs independent of the chart.

## Try a sudden change

With GCC, you can also run the same checks without CMake.

```sh
g++ -std=c++20 -O2 main.cpp logic.cpp -o light
printf '5\n0\n1023\n1023\n1023\n512\n' | ./light
python3 -I -B response.py --check ./light
```

Expected RGB triples

```text
0 0 255
127 79 128
214 134 41
243 152 12
195 122 60
```

The same maximum input appears three times. Red ramps from 127 to 243 as the filter catches up. The half-scale sample at the end still leans warm because it carries the previous state.

## Reproduce the plot

Run `python3 -I -B response.py --write ./light` to replace the CSV and SVG after reviewing the executable's output. For a single-configuration CMake build, use `./build/light` as the executable path. The script launches a fresh process for each sequence. It reads the RGB triples directly from standard output and uses the same triples for the data table, curves and color strip.

## Scope

Use a nonnegative count followed by that many integers from 0 through 1023. A zero count prints `EMPTY`. The program assumes bounded, well-formed input and at least 32-bit integers. Out-of-range values can overflow the arithmetic. The response depends on the sampling rate. There is no physical LED calibration or device access.

Gemma 4 12B chose the signal path from a constrained design menu and generated the source. The frozen implementation passed four practice examples and four independent cases in isolated Docker runs. A separate review checked the source before publication.
