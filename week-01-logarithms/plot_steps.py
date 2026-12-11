"""Measure binary search's worst case and draw it against log2(n).

Run after your binary_search and worst_case_steps pass their tests:
    python plot_steps.py
Then open steps.svg in a browser.
"""
import math

from logs import binary_search, worst_case_steps

W, H, PAD = 760, 420, 56
sizes = sorted({int(round(1.25**i)) for i in range(0, 63)})  # 1 up to about 1.2 million

points = []
for n in sizes:
    items = list(range(n))
    # Probe the ends, the middle and the misses: the worst case hides at the edges.
    probes = {0, n - 1, n // 2, -1, n, *range(0, n, max(1, n // 200))}
    worst = max(binary_search(items, t)[1] for t in probes)
    points.append((n, worst))

max_x = math.log2(sizes[-1])
max_y = max(w for _, w in points) + 2
sx = lambda n: PAD + (math.log2(n) / max_x) * (W - 2 * PAD)
sy = lambda y: H - PAD - (y / max_y) * (H - 2 * PAD)

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif" font-size="13">',
       f'<rect width="{W}" height="{H}" fill="white"/>',
       f'<text x="{PAD}" y="28" font-size="17" font-weight="bold">Binary search: worst-case comparisons vs list size</text>']
for y in range(0, max_y + 1, 5):
    svg.append(f'<line x1="{PAD}" x2="{W-PAD}" y1="{sy(y)}" y2="{sy(y)}" stroke="#e5e5e5"/><text x="{PAD-8}" y="{sy(y)+4}" text-anchor="end">{y}</text>')
for p in range(0, int(max_x) + 1, 4):
    svg.append(f'<text x="{sx(2**p)}" y="{H-PAD+20}" text-anchor="middle">{2**p:,}</text>')
svg.append(f'<text x="{W/2}" y="{H-12}" text-anchor="middle">list size n (log scale: each tick is 16x bigger)</text>')
curve = " ".join(f"{sx(n):.1f},{sy(worst_case_steps(n)):.1f}" for n in sizes)
svg.append(f'<polyline points="{curve}" fill="none" stroke="#2342d6" stroke-width="2.5"/>')
for n, w in points:
    svg.append(f'<circle cx="{sx(n):.1f}" cy="{sy(w):.1f}" r="3.5" fill="#ff5a3c"/>')
svg.append(f'<text x="{W-PAD}" y="{PAD+10}" text-anchor="end" fill="#2342d6">line: your worst_case_steps(n)</text>')
svg.append(f'<text x="{W-PAD}" y="{PAD+28}" text-anchor="end" fill="#ff5a3c">dots: measured</text></svg>')

open("steps.svg", "w").write("\n".join(svg))
bad = [(n, w) for n, w in points if w != worst_case_steps(n)]
print(f"Wrote steps.svg with {len(points)} sizes up to {sizes[-1]:,}.")
print("Every dot sits on the line." if not bad else f"Mismatches: {bad[:5]}")
