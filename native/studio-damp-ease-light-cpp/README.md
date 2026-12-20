# From a gesture to a light

A controller sends a value every frame. Feeding raw values directly to a light makes tiny movements visible as flicker. This C++20 filter blends each new sample with the preceding filtered value and applies an integer smoothstep curve. It prints a blue-to-amber RGB sequence.

## Try a sudden change

Use an isolated build environment with a C++20 compiler.

```sh
g++ -std=c++20 -O2 main.cpp logic.cpp -o light
printf '5\n0\n1023\n1023\n1023\n512\n' | ./light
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

## Scope

Use a nonnegative count followed by that many integers from 0 through 1023. A zero count prints `EMPTY`. The program assumes bounded, well-formed input and at least 32-bit integers. Out-of-range values can overflow the arithmetic. The response depends on the sampling rate. There is no physical LED calibration or device access.

Gemma 4 12B chose the signal path from a constrained design menu and generated the source. The frozen implementation passed four practice examples and four independent cases in isolated Docker runs. A separate review checked the source before publication.
