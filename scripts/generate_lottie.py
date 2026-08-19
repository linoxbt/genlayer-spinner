#!/usr/bin/env python3
"""Hand-authors the GenLayer spinner as a bodymovin (Lottie) JSON file.

Composition: a static GenLayer mark (real brand geometry, straight-edged
polygons parsed from the official brand SVG) centered inside two rotating
rings — a primary Kinetic-Cobalt comet-trail ring (gradient stroke + trim
path) and a thinner, slower counter-rotating secondary ring for depth.
Both rings complete a whole number of turns over the 10s loop so frame 0
and frame `op` are pixel-identical: the loop is seamless, and the same
resting pose is what you see if the animation is held on its last frame.
"""
import json
import math
import re
import sys

FR = 60
DURATION_S = 10
OP = FR * DURATION_S  # 600

W = H = 240
CX = CY = 120.0

K = 0.5522847498  # cubic-bezier circle constant

COBALT = (0x11 / 255, 0x0F / 255, 0xFF / 255)


def hex_to_unit(hexstr):
    hexstr = hexstr.lstrip("#")
    r = int(hexstr[0:2], 16) / 255
    g = int(hexstr[2:4], 16) / 255
    b = int(hexstr[4:6], 16) / 255
    return (r, g, b)


def parse_polygons(svg_path):
    with open(svg_path) as f:
        svg = f.read()
    polys = []
    for m in re.finditer(r'points="([^"]+)"', svg):
        nums = [float(x) for x in m.group(1).split()]
        pts = list(zip(nums[0::2], nums[1::2]))
        # dedupe closing point if it matches the first
        if len(pts) > 1 and pts[0] == pts[-1]:
            pts = pts[:-1]
        polys.append(pts)
    return polys


def mark_shapes(svg_path, scale, fill_color):
    """Build Lottie path shapes for the mark, centered at local origin."""
    polys = parse_polygons(svg_path)
    all_pts = [p for poly in polys for p in poly]
    xs = [p[0] for p in all_pts]
    ys = [p[1] for p in all_pts]
    bbox_cx = (min(xs) + max(xs)) / 2
    bbox_cy = (min(ys) + max(ys)) / 2

    shapes = []
    for i, poly in enumerate(polys):
        verts = [[(x - bbox_cx) * scale, (y - bbox_cy) * scale] for x, y in poly]
        zeros = [[0, 0] for _ in verts]
        shapes.append({
            "ty": "sh",
            "nm": f"mark-part-{i}",
            "ks": {
                "a": 0,
                "k": {"c": True, "v": verts, "i": zeros, "o": zeros},
            },
        })

    fill = {
        "ty": "fl",
        "nm": "mark-fill",
        "c": {"a": 0, "k": [fill_color[0], fill_color[1], fill_color[2], 1]},
        "o": {"a": 0, "k": 100},
        "r": 1,
    }

    transform = group_transform()

    return {
        "ty": "gr",
        "nm": "mark-group",
        "it": shapes + [fill, transform],
    }


def group_transform(position=(0, 0), anchor=(0, 0), scale=(100, 100)):
    return {
        "ty": "tr",
        "p": {"a": 0, "k": list(position)},
        "a": {"a": 0, "k": list(anchor)},
        "s": {"a": 0, "k": list(scale)},
        "r": {"a": 0, "k": 0},
        "o": {"a": 0, "k": 100},
        "sk": {"a": 0, "k": 0},
        "sa": {"a": 0, "k": 0},
    }


def circle_path(radius):
    """Clockwise 4-point bezier circle centered at origin, starting at top."""
    r = radius
    c = K * r
    v = [[0, -r], [r, 0], [0, r], [-r, 0]]
    i = [[-c, 0], [0, -c], [c, 0], [0, c]]
    o = [[c, 0], [0, c], [-c, 0], [0, -c]]
    return {
        "ty": "sh",
        "nm": "ring-circle",
        "ks": {"a": 0, "k": {"c": True, "v": v, "i": i, "o": o}},
    }


def linear_rotation_keyframe(end_degrees):
    return {
        "a": 1,
        "k": [
            {"t": 0, "s": [0], "e": [end_degrees], "o": {"x": [0], "y": [0]}, "i": {"x": [1], "y": [1]}},
            {"t": OP, "s": [end_degrees]},
        ],
    }


def gradient_stroke(width, color, tail_point, head_point, tail_alpha=0.04, head_alpha=1.0):
    r, g, b = color
    k = [0, r, g, b, 1, r, g, b, 0, tail_alpha, 1, head_alpha]
    return {
        "ty": "gs",
        "nm": "comet-gradient-stroke",
        "o": {"a": 0, "k": 100},
        "w": {"a": 0, "k": width},
        "lc": 2,
        "lj": 2,
        "t": 1,
        "s": {"a": 0, "k": list(tail_point)},
        "e": {"a": 0, "k": list(head_point)},
        "g": {"p": 2, "k": {"a": 0, "k": k}},
    }


def solid_stroke(width, color, opacity):
    r, g, b = color
    return {
        "ty": "st",
        "nm": "secondary-stroke",
        "c": {"a": 0, "k": [r, g, b, 1]},
        "o": {"a": 0, "k": opacity},
        "w": {"a": 0, "k": width},
        "lc": 2,
        "lj": 2,
    }


def trim_path(end_pct):
    return {
        "ty": "tm",
        "nm": "comet-trim",
        "s": {"a": 0, "k": 0},
        "e": {"a": 0, "k": end_pct},
        "o": {"a": 0, "k": 0},
        "m": 1,
    }


def arc_endpoint(radius, sweep_fraction):
    """Point on the clockwise-from-top circle at the given fraction of a turn."""
    theta = 2 * math.pi * sweep_fraction
    return (radius * math.sin(theta), -radius * math.cos(theta))


def primary_ring_layer(index):
    radius = 104
    stroke_w = 9
    sweep = 0.88
    tail = arc_endpoint(radius, 0)
    head = arc_endpoint(radius, sweep)
    group = {
        "ty": "gr",
        "nm": "primary-ring-group",
        "it": [
            circle_path(radius),
            trim_path(sweep * 100),
            gradient_stroke(stroke_w, COBALT, tail, head),
            group_transform(),
        ],
    }
    return shape_layer(index, "Primary Ring (comet)", [group], rotation_deg=1080)


def secondary_ring_layer(index, accent_color, opacity):
    radius = 84
    stroke_w = 3
    sweep = 0.7
    group = {
        "ty": "gr",
        "nm": "secondary-ring-group",
        "it": [
            circle_path(radius),
            trim_path(sweep * 100),
            solid_stroke(stroke_w, accent_color, opacity),
            group_transform(),
        ],
    }
    return shape_layer(index, "Secondary Ring (depth)", [group], rotation_deg=-720)


def shape_layer(index, name, shapes, rotation_deg):
    return {
        "ddd": 0,
        "ind": index,
        "ty": 4,
        "nm": name,
        "sr": 1,
        "ks": {
            "o": {"a": 0, "k": 100},
            "r": linear_rotation_keyframe(rotation_deg),
            "p": {"a": 0, "k": [CX, CY, 0]},
            "a": {"a": 0, "k": [0, 0, 0]},
            "s": {"a": 0, "k": [100, 100, 100]},
        },
        "ao": 0,
        "shapes": shapes,
        "ip": 0,
        "op": OP,
        "st": 0,
        "bm": 0,
    }


def eased_kf(t, value):
    return {"t": t, "s": [value], "o": {"x": [0.42], "y": [0]}, "i": {"x": [0.58], "y": [1]}}


def mark_layer(index, svg_path, fill_color):
    group = mark_shapes(svg_path, scale=0.85, fill_color=fill_color)
    scale_kf = [
        {**eased_kf(0, 100), "e": [104]},
        {**eased_kf(OP // 2, 104), "e": [100]},
        {"t": OP, "s": [100]},
    ]
    # scale keyframes need [x,y,z] triplets
    for kf in scale_kf:
        kf["s"] = [kf["s"][0], kf["s"][0], 100]
        if "e" in kf:
            kf["e"] = [kf["e"][0], kf["e"][0], 100]

    opacity_kf = [
        {**eased_kf(0, 94), "e": [100]},
        {**eased_kf(OP // 2, 100), "e": [94]},
        {"t": OP, "s": [94]},
    ]

    return {
        "ddd": 0,
        "ind": index,
        "ty": 4,
        "nm": "GenLayer Mark",
        "sr": 1,
        "ks": {
            "o": {"a": 1, "k": opacity_kf},
            "r": {"a": 0, "k": 0},
            "p": {"a": 0, "k": [CX, CY, 0]},
            "a": {"a": 0, "k": [0, 0, 0]},
            "s": {"a": 1, "k": scale_kf},
        },
        "ao": 0,
        "shapes": [group],
        "ip": 0,
        "op": OP,
        "st": 0,
        "bm": 0,
    }


def build(name, mark_svg, mark_fill_hex, secondary_hex, secondary_opacity):
    mark_fill = hex_to_unit(mark_fill_hex)
    secondary_color = hex_to_unit(secondary_hex)

    layers = [
        secondary_ring_layer(1, secondary_color, secondary_opacity),
        primary_ring_layer(2),
        mark_layer(3, mark_svg, mark_fill),
    ]

    return {
        "v": "5.9.6",
        "fr": FR,
        "ip": 0,
        "op": OP,
        "w": W,
        "h": H,
        "nm": name,
        "ddd": 0,
        "assets": [],
        "layers": layers,
        "markers": [],
    }


def main():
    root = "/root/genlottie"
    light = build(
        "GenLayer Spinner (Light)",
        f"{root}/assets/brand/genlayer-mark-black.svg",
        mark_fill_hex="070707",       # Carbon Void
        secondary_hex="606060",       # Asphalt
        secondary_opacity=35,
    )
    dark = build(
        "GenLayer Spinner (Dark)",
        f"{root}/assets/brand/genlayer-mark-white.svg",
        mark_fill_hex="FFFFFF",       # Photon
        secondary_hex="CACACA",       # Chassis
        secondary_opacity=35,
    )

    with open(f"{root}/assets/genlayer-spinner-light.json", "w") as f:
        json.dump(light, f, separators=(",", ":"))
    with open(f"{root}/assets/genlayer-spinner-dark.json", "w") as f:
        json.dump(dark, f, separators=(",", ":"))

    for variant, data in (("light", light), ("dark", dark)):
        duration = (data["op"] - data["ip"]) / data["fr"]
        assert duration == DURATION_S, f"{variant} duration {duration} != {DURATION_S}"
        assert data["layers"][1]["ks"]["r"]["k"][-1]["s"][0] % 360 == 0
        assert data["layers"][0]["ks"]["r"]["k"][-1]["s"][0] % 360 == 0

    print("OK: both variants written, 10.0s duration, whole-turn seamless loops verified")


if __name__ == "__main__":
    sys.exit(main())
