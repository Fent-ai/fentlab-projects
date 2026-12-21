"""Reproduce the chart from the actual light executable. Python 3.9+, no packages."""

import argparse
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = [0] * 4 + [1023] * 10 + [0] * 10
EXAMPLES = {
    "example": (
        [0, 1023, 1023, 1023, 512],
        ["0 0 255", "127 79 128", "214 134 41", "243 152 12", "195 122 60"],
    ),
    "empty": ([], ["EMPTY"]),
    "boundaries": ([0, 0, 1023, 0], ["0 0 255", "0 0 255", "127 79 128", "39 24 216"]),
}


def run(exe: Path, inputs: list[int]) -> list[str]:
    data = f"{len(inputs)}\n" + "".join(f"{n}\n" for n in inputs)
    result = subprocess.run(
        [str(exe)],
        input=data,
        capture_output=True,
        check=True,
        timeout=3,
        text=True,
        encoding="ascii",
    )
    return result.stdout.splitlines()


def response(exe: Path) -> list[tuple[int, ...]]:
    lines = run(exe, STEPS)
    if len(lines) != len(STEPS):
        raise SystemExit(f"Expected {len(STEPS)} RGB triples, received {len(lines)}")
    rows = []
    for frame, (x, line) in enumerate(zip(STEPS, lines), start=1):
        r, g, b = map(int, line.split())
        if r + b != 255 or not (0 <= r <= 255 and 0 <= g <= 160):
            raise SystemExit(f"Frame {frame} is outside the output range")
        rows.append((frame, x, r, g, b))
    return rows


def plot(rows: list[tuple[int, ...]]) -> str:
    """Plot evenly spaced frames and an RGB swatch for each emitted triple."""
    palette = ("#ff816d", "#67e3af", "#68b7ff")
    muted = "#abbcd3"
    svg = [
        (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 558" role="img" '
            'aria-labelledby="title desc">'
        ),
        '<title id="title">Gesture light step response</title>',
        (
            '<desc id="desc">The controller changes from zero to 1023 at frame 5 '
            "and back to zero at frame 15. RGB values transition over several frames. "
            "A strip shows the actual color of each frame.</desc>"
        ),
        '<rect width="960" height="558" fill="#101826" rx="16"/>',
        '<g font-family="Segoe UI, Arial, sans-serif" font-size="15" fill="#edf4ff">',
        '<text x="30" y="46" font-size="28" font-weight="700">From blue to amber and back</text>',
        '<text x="31" y="76" fill="#abbcd3">One step up, one step down. Each dot is a frame.</text>',
        '<rect x="210" y="110" width="360" height="316" rx="6" fill="#ffb54f" opacity=".055"/>',
    ]

    def x(frame: int) -> int:
        return 84 + 36 * (frame - 1)

    def y(value: int) -> int:
        return 411 - round(value * 187 / 255)

    def axis(pos: int, label: int) -> None:
        svg.append(f'<path stroke="#314159" d="M66 {pos}H930"/>')
        svg.append(
            f'<text x="54" y="{pos + 5}" fill="{muted}" text-anchor="end">{label}</text>'
        )

    for i, name in enumerate(("Red", "Green", "Blue")):
        pos = 668 + i * 96
        svg.append(f'<circle cx="{pos}" cy="42" r="5" fill="{palette[i]}"/>')
        svg.append(f'<text x="{pos + 13}" y="47">{name}</text>')

    svg.append(f'<text x="28" y="115" fill="{muted}" font-weight="600">INPUT</text>')
    axis(138, 1023)
    axis(174, 0)
    step = "M66 174"
    previous = 0
    for frame, value, *_ in rows:
        if value != previous:
            step += f"H{x(frame) - 18}V{174 - round(36 * value / 1023)}"
            previous = value
    svg.append(f'<path d="{step}H930" stroke="#ffbf70" stroke-width="3" fill="none"/>')
    svg.append(f'<text x="28" y="211" fill="{muted}" font-weight="600">RGB</text>')
    for v in (255, 192, 128, 64, 0):
        axis(y(v), v)
    for pos in (210, 570):
        svg.append(
            f'<path d="M{pos} 183V427" stroke="#b2977d" stroke-dasharray="4 5"/>'
        )

    for col, color in enumerate(palette, start=2):
        points = [(x(row[0]), y(row[col])) for row in rows]
        coords = " ".join(f"{a},{b}" for a, b in points)
        svg.append(
            f'<polyline points="{coords}" stroke="{color}" stroke-width="3" fill="none"/>'
        )
        for a, b in points:
            svg.append(f'<circle cx="{a}" cy="{b}" r="4" fill="{color}"/>')
    for frame, _, r, g, b in rows:
        svg.append(
            f'<rect x="{x(frame) - 17}" y="443" width="34" height="37" rx="4" '
            f'fill="#{r:02x}{g:02x}{b:02x}"><title>Frame {frame} · RGB {r}, {g}, {b}</title></rect>'
        )
        svg.append(
            f'<text x="{x(frame)}" y="505" fill="{muted}" text-anchor="middle">{frame}</text>'
        )
    svg.extend(
        ['<text x="498" y="537" text-anchor="middle">Frame</text>', "</g>", "</svg>"]
    )
    return "\n".join(svg) + "\n"


def artifacts(exe: Path, write: bool) -> None:
    rows = response(exe)
    csv = "frame,input,red,green,blue\n" + "".join(
        ",".join(map(str, row)) + "\n" for row in rows
    )
    for name, expected in (("response.csv", csv), ("response.svg", plot(rows))):
        path = HERE / name
        if write:
            path.write_bytes(expected.encode("utf-8"))
        elif not path.is_file() or path.read_text(encoding="utf-8") != expected:
            raise SystemExit(
                f"{name} is stale. Review the output before using --write."
            )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="regenerate the CSV and SVG")
    mode.add_argument(
        "--check", action="store_true", help="check the executable and saved outputs"
    )
    parser.add_argument("binary", type=Path)
    parser.add_argument(
        "--case", choices=(*EXAMPLES, "artifacts"), help="run a single check"
    )
    args = parser.parse_args()
    if args.write and args.case:
        parser.error("--case is only valid with --check")
    exe = args.binary.resolve(strict=True)
    for name, (inputs, expected) in EXAMPLES.items():
        if args.case in (None, name):
            if run(exe, inputs) != expected:
                raise SystemExit(f"Unexpected output for {name}")
            print(f"Passed {name}")
    if args.case in (None, "artifacts"):
        artifacts(exe, args.write)
        print("Updated CSV and SVG" if args.write else "Matched CSV and SVG")


if __name__ == "__main__":
    main()
