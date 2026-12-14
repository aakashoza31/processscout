import sand3d as s3d
import math


def sliding_gate():
    part_b = part_b_body()
    panel_carriage = gate_leaf(part_b, "panel_carriage", x=-1198.95, y=401.52, z=0.42)
    return s3d.assembly("sliding_gate", part_b, panel_carriage)


def gate_leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    panel_carriage = s3d.at(panel_carriage_body(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_slide", panel_carriage, frame, kind="prismatic", range=(-240, 240))
    return panel_carriage


def part_b_body():
    square_tube_1 = s3d.transform(square_tube("square_tube_1"), x=-820.95, y=-781.48, z=350.42)
    guide_bracket_piece = s3d.transform(guide_bracket("guide_bracket"), x=-400.95, y=-198.98, z=890.42)
    square_tube_2 = s3d.transform(square_tube("square_tube_2"), x=-1180.95, y=-781.48, z=350.42)
    square_tube_3 = s3d.transform(square_tube("square_tube_3"), x=-1180.95, y=383.52, z=350.42)
    square_tube_4 = s3d.transform(square_tube("square_tube_4"), x=379.05, y=-76.48, z=350.42)
    square_tube_5 = s3d.transform(square_tube("square_tube_5"), x=379.05, y=383.52, z=350.42)
    return s3d.group(
        "part_b_body", square_tube_1, guide_bracket_piece, square_tube_2, square_tube_3, square_tube_4, square_tube_5
    )


def panel_carriage_body(name):
    piece = s3d.transform(gate_panel(f"{name}_piece"), x=1200, y=200, z=1199.61)
    return s3d.group(name, piece)


def square_tube(name, w=40, length=700, wall=2):
    outer = s3d.extrude(name, s3d.rect(w, w), length, both=True)
    inner_width = w - 2 * wall
    bore = s3d.extrude("inner", s3d.rect(inner_width, inner_width), length + 2, both=True)
    return s3d.cut(outer, bore)


def guide_bracket(
    name,
    w=1600,
    d=1205,
    h=380,
    t=30,
    leg=400,
    radius=200,
    block_w=472.22,
    block_d=513.81,
    rail_end=372.22,
    rail_d=160,
    notch=295,
    notch_angle=40,
    notch_x=-577.54,
    notch_y=331.53,
):
    ymax = d / 2
    cx = -w / 2 + leg + radius
    cy = ymax - leg - radius / 2 - radius
    outline = s3d.poly(
        [
            (-w / 2, -d / 2),
            (-w / 2 + leg, -d / 2),
            (-w / 2 + leg, cy),
            s3d.arc(center=(cx, cy), r=radius, start=180, end=90),
            (w / 2, cy + radius),
            (w / 2, ymax),
            (-w / 2, ymax),
        ]
    )
    base = s3d.at(s3d.extrude(name, outline, t), z=-h / 2)
    left = -w / 2
    right = left + block_w
    low = ymax - block_d
    angle = math.radians(notch_angle)
    corner_x = notch_x + notch / 2 * (math.sin(angle) - math.cos(angle))
    corner_y = notch_y - notch / 2 * (math.sin(angle) + math.cos(angle))
    bottom_x = corner_x + (low - corner_y) / math.tan(angle)
    edge_y = corner_y + (right - corner_x) * math.tan(angle)
    tower = s3d.at(
        s3d.extrude(
            "tower", s3d.poly([(left, low), (bottom_x, low), (right, edge_y), (right, ymax), (left, ymax)]), h - t
        ),
        z=-h / 2 + t,
    )
    tower = diagonal_recess(tower, notch, notch_angle, notch_x, notch_y, h / 2 - t, h - 3 * t)
    rail = s3d.at(
        s3d.box("rail", rail_end - right, rail_d, h / 2 - t),
        x=(right + rail_end) / 2,
        y=ymax - rail_d / 2,
        z=-h / 2 + t,
    )
    return s3d.join(base, tower, rail)


def diagonal_recess(ob, width, angle, x, y, top, depth):
    frame = s3d.Frame((x, y, top), normal=(0, 0, 1)).turn(rz=angle)
    return s3d.pocket(ob, s3d.rect(width, width), depth=depth, on=frame)


def gate_panel(name):
    return s3d.extrude(name, s3d.rect(2400.0, 400.0), 2400.0, both=True)
