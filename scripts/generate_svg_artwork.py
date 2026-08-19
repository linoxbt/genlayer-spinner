#!/usr/bin/env python3
"""Static SVG artwork for the spinner composition — the source-of-truth
visual the Lottie animation is built from (same geometry/coordinates)."""
import math
import sys

sys.path.insert(0, "/root/genlottie/scripts")
from generate_lottie import parse_polygons, arc_endpoint, K  # noqa: E402

W = H = 240
CX = CY = 120


def polygon_path(pts, scale, bbox_cx, bbox_cy):
    coords = " ".join(f"{(x - bbox_cx) * scale + CX:.2f},{(y - bbox_cy) * scale + CY:.2f}" for x, y in pts)
    return f'<polygon points="{coords}" />'


def arc_svg_path(radius, sweep_fraction):
    """SVG arc path (clockwise from top) for `sweep_fraction` of a full turn."""
    large_arc = 1 if sweep_fraction > 0.5 else 0
    start = (CX, CY - radius)
    ex, ey = arc_endpoint(radius, sweep_fraction)
    end = (CX + ex, CY + ey)
    return (
        f'<path d="M {start[0]:.2f} {start[1]:.2f} '
        f'A {radius} {radius} 0 {large_arc} 1 {end[0]:.2f} {end[1]:.2f}" />'
    )


def main():
    svg_path = "/root/genlottie/assets/brand/genlayer-mark-black.svg"
    polys = parse_polygons(svg_path)
    all_pts = [p for poly in polys for p in poly]
    xs = [p[0] for p in all_pts]
    ys = [p[1] for p in all_pts]
    bbox_cx = (min(xs) + max(xs)) / 2
    bbox_cy = (min(ys) + max(ys)) / 2
    scale = 0.85

    mark_polys = "\n    ".join(polygon_path(p, scale, bbox_cx, bbox_cy) for p in polys)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
  <title>GenLayer Spinner — source artwork</title>
  <desc>Static composition: GenLayer mark centered inside a Kinetic Cobalt comet-trail ring and a thinner secondary depth ring. The Lottie animation rotates the two ring groups continuously and breathes the mark's scale/opacity; this file is the resting (frame 0) pose.</desc>
  <g id="secondary-ring" fill="none" stroke="#606060" stroke-width="3" stroke-linecap="round" opacity="0.35">
    {arc_svg_path(84, 0.7)}
  </g>
  <g id="primary-ring" fill="none" stroke="#110FFF" stroke-width="9" stroke-linecap="round">
    {arc_svg_path(104, 0.88)}
  </g>
  <g id="genlayer-mark" fill="#070707">
    {mark_polys}
  </g>
</svg>
'''
    with open("/root/genlottie/assets/spinner-artwork.svg", "w") as f:
        f.write(svg)
    print("wrote assets/spinner-artwork.svg")


if __name__ == "__main__":
    main()
